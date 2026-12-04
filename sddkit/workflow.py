"""Change generation and structural validation; never grants authorization."""
import re
from datetime import date
from pathlib import Path

from .installer import ROOT, safe_path, transact

BASE = "docs/sdd/changes"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
CHANGE = re.compile(r"(\d+)-[a-z0-9]+(?:-[a-z0-9]+)*\Z")
TASK = re.compile(r"^## (T-\d+)\b.*$", re.M)


def changes(root):
    folder = safe_path(root, BASE + "/.probe").parent
    if not folder.exists():
        return []
    result = []
    for path in sorted(folder.iterdir()):
        if CHANGE.fullmatch(path.name):
            safe_path(root, BASE + "/" + path.name + "/spec.md")
            if not path.is_dir():
                raise ValueError("Invalid change directory: " + path.name)
            result.append(path.name)
    return result


def new(root, name):
    if not SLUG.fullmatch(name) or len(name) > 80:
        raise ValueError("Use a lowercase hyphenated slug of at most 80 characters")
    existing = changes(root)
    if any(x.split("-", 1)[1] == name for x in existing):
        raise ValueError("Change already exists: " + name)
    number = max((int(x.split("-", 1)[0]) for x in existing), default=0) + 1
    change = f"{number:03d}-{name}"
    output = {}
    for kind in ("spec", "plan", "tasks"):
        source = safe_path(root, "docs/sdd/templates/" + kind + ".md")
        content = source.read_text(encoding="utf-8")
        content = content.replace("[name]", name.replace("-", " ")).replace("[YYYY-MM-DD]", date.today().isoformat())
        content = content.replace("Draft | In Review | Approved | Superseded", "Draft").replace("Draft | In Review | Approved", "Draft")
        content = content.replace("Proposed | Ready | In Progress | In Review | Done", "Proposed")
        content = content.replace("**Spec:** [link]", "**Spec:** [spec](spec.md)").replace("**Plan:** [link]", "**Plan:** [plan](plan.md)")
        output[f"{BASE}/{change}/{kind}.md"] = content.encode()
    if any(safe_path(root, p).exists() for p in output):
        raise ValueError("Change destination already exists")
    transact(root, output)
    print(change)
    return 0


def field(body, key):
    match = re.search(r"^- \*\*" + re.escape(key) + r":\*\*\s*(.+)$", body, re.M)
    return match.group(1).strip() if match else ""


def populated(value):
    return bool(value and not value.startswith("[") and "|" not in value)


def validate(root, change=None, phase="draft"):
    names = changes(root)
    if change is not None:
        if change not in names:
            raise ValueError("Unknown change: " + change)
        names = [change]
    errors = []
    for name in names:
        docs = {}
        for kind in ("spec", "plan", "tasks"):
            path = safe_path(root, f"{BASE}/{name}/{kind}.md")
            if not path.is_file():
                errors.append(f"{name}: missing {kind}.md")
                continue
            docs[kind] = path.read_text(encoding="utf-8")
        if len(docs) != 3:
            continue
        spec, plan, tasks = (docs[k] for k in ("spec", "plan", "tasks"))
        for body, headings in ((spec, ("Goal", "Scope", "Requirements and acceptance criteria")), (plan, ("Approach", "Verification"))):
            for heading in headings:
                if not re.search(r"^## " + re.escape(heading) + r"\s*$", body, re.M):
                    errors.append(f"{name}: missing section {heading}")
        for kind, body, allowed in (("spec", spec, ("Draft", "In Review", "Approved", "Superseded")), ("plan", plan, ("Draft", "In Review", "Approved"))):
            if field(body, "Status") not in allowed:
                errors.append(f"{name}: invalid {kind} status")
        matches = list(TASK.finditer(tasks))
        ids = [m.group(1) for m in matches]
        if not ids or len(ids) != len(set(ids)):
            errors.append(f"{name}: missing or duplicate task IDs")
        graph = {}
        for i, match in enumerate(matches):
            body = tasks[match.end():matches[i+1].start() if i+1 < len(matches) else len(tasks)]
            ident = match.group(1)
            state = field(body, "Status")
            if state not in ("Proposed", "Ready", "In Progress", "In Review", "Done"):
                errors.append(f"{name}: {ident} invalid status")
            deps = re.findall(r"T-\d+", field(body, "Depends on"))
            graph[ident] = deps
            for dep in deps:
                if dep not in ids:
                    errors.append(f"{name}: {ident} unknown dependency {dep}")
            if state == "Done" or phase == "done":
                if state != "Done" or not populated(field(body, "Evidence/outstanding work")):
                    errors.append(f"{name}: {ident} missing completion evidence or status")
            if phase != "draft":
                for key in ("Requirements", "Acceptance", "Verification", "Files/components"):
                    if not populated(field(body, key)):
                        errors.append(f"{name}: {ident} incomplete {key}")
                for req in re.findall(r"(?:REQ|AC)-\d+", field(body, "Requirements")):
                    if not re.search(r"\b" + re.escape(req) + r"\b", spec):
                        errors.append(f"{name}: {ident} unknown requirement {req}")
        visiting, seen = set(), set()
        def visit(node):
            if node in visiting:
                errors.append(f"{name}: dependency cycle at {node}")
                return
            if node in seen or node not in graph:
                return
            visiting.add(node)
            for dep in graph[node]:
                visit(dep)
            visiting.remove(node)
            seen.add(node)
        for node in graph:
            visit(node)
    for error in errors:
        print("ERROR: " + error)
    print(f"Validated {len(names)} change(s); {len(errors)} error(s). Structural checks do not grant approval.")
    return int(bool(errors))


def status(root):
    for name in changes(root):
        path = safe_path(root, f"{BASE}/{name}/spec.md")
        print(name + ": " + (field(path.read_text(encoding="utf-8"), "Status") if path.exists() else "Missing spec"))
    return 0


def interactive_policy():
    text = (ROOT / "templates/project/docs/sdd/project-policy.md").read_text(encoding="utf-8")
    for placeholder, question in [
        ("[lightweight | standard | strict]", "Process level"),
        ("[who approves specs, plans, tasks, and scope changes]", "Required approvals"),
        ("[tool/URL or none]", "Tracker"),
        ("[statuses or explicit mechanism]", "Authorization signal"),
        ("[commands and criteria]", "Verification commands"),
        ("[merge, release, deployment, spending, etc.]", "Additional authorization"),
        ("[..]", "Prohibited actions"),
    ]:
        answer = input(question + " (blank to keep placeholder): ").strip()
        if answer:
            text = text.replace(placeholder, answer)
    return text.encode()
