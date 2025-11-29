from datetime import datetime, date
from collections import defaultdict, deque

DATE_FORMAT = "%Y-%m-%d"

def parse_date(s):
    try:
        return datetime.strptime(s, DATE_FORMAT).date()
    except Exception:
        return None

def detect_cycle(tasks):
    """
    tasks: list of dicts with implicit 'id' (or index)
    dependencies refer to integer ids (indexes or task ids)
    Returns True if cycle detected.
    """
    # Build adjacency using indices: we expect dependencies to be indexes or ids.
    n = len(tasks)
    id_map = {}  # map task id (if present) to index
    for i, t in enumerate(tasks):
        if 'id' in t:
            id_map[t['id']] = i

    adj = [[] for _ in range(n)]
    for i, t in enumerate(tasks):
        deps = t.get('dependencies', []) or []
        for d in deps:
            if isinstance(d, int):
                j = id_map.get(d, None) if id_map else (d if 0 <= d < n else None)
                if j is not None and 0 <= j < n:
                    adj[j].append(i)  # edge j -> i (j blocked -> i depends on j)
    # Kahn's algorithm
    indeg = [0]*n
    for u in range(n):
        for v in adj[u]:
            indeg[v] += 1
    q = deque([i for i in range(n) if indeg[i] == 0])
    visited = 0
    while q:
        u = q.popleft()
        visited += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return visited != n

def days_until(due_date):
    if due_date is None:
        return None
    today = date.today()
    return (due_date - today).days

def calculate_score(task, all_tasks=None, strategy="smart"):
    """
    Returns (score: float, explanation: str)
    strategy controls weighting: "smart", "fastest", "impact", "deadline"
    Task should include: title, due_date (YYYY-MM-DD), estimated_hours, importance (1-10), dependencies (list)
    """
    # defaults and validation
    importance = task.get('importance')
    if importance is None or not isinstance(importance, (int, float)):
        importance = 5
    estimated = task.get('estimated_hours')
    if estimated is None or not isinstance(estimated, (int, float)):
        estimated = 5
    deps = task.get('dependencies') or []
    due = parse_date(task.get('due_date')) if task.get('due_date') else None

    # compute sub-scores (normalized roughly to 0-20)
    # Urgency: overdue -> high, near due higher.
    d_left = days_until(due)
    if d_left is None:
        urgency_score = 5  # unknown date: neutral
    elif d_left < 0:
        urgency_score = 20
    else:
        # mapping: 0 days => 15, 1 => 12, 3 => 9, 7 => 5, 30 => 0
        if d_left <= 0:
            urgency_score = 15
        elif d_left <= 1:
            urgency_score = 12
        elif d_left <= 3:
            urgency_score = 9
        elif d_left <= 7:
            urgency_score = 6
        elif d_left <= 30:
            urgency_score = 3
        else:
            urgency_score = 0

    # Importance: map 1-10 to 0-20
    importance_score = max(0, min(10, importance)) * 2

    # Effort: smaller estimated_hours -> better. Map estimated 0-10 -> 0-12
    eff_raw = max(0, min(12, estimated))
    effort_score = max(0, 12 - eff_raw)

    # Dependencies: a task that blocks many others is more important.
    dependency_score = len(deps) * 3

    # Base weighted combination (smart)
    if strategy == "fastest":
        score = (effort_score * 0.6) + (importance_score * 0.2) + (urgency_score * 0.2) + dependency_score
    elif strategy == "impact":
        score = (importance_score * 0.7) + (urgency_score * 0.2) + (effort_score * 0.1) + dependency_score
    elif strategy == "deadline":
        score = (urgency_score * 0.7) + (importance_score * 0.2) + (effort_score * 0.1) + dependency_score
    else:  # smart balanced
        score = (importance_score * 0.4) + (urgency_score * 0.3) + (effort_score * 0.2) + dependency_score

    explanation = (
        f"urgency={urgency_score:.1f}, importance={importance_score:.1f}, "
        f"effort={effort_score:.1f}, dependencies={dependency_score:.1f}, strategy={strategy}"
    )
    # final normalization (optional)
    return round(float(score), 2), explanation
