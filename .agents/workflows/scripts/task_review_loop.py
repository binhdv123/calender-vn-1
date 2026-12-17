"""Reusable Antigravity Dynamic Workflow for Lịch Việt Multi-Agent Dev + Review Loop.

Executed via Antigravity `run_workflow` tool (supports top-level `await` via
`ast.PyCF_ALLOW_TOP_LEVEL_AWAIT`; validate syntax with:
`python3 -c "import ast; compile(open('.agents/workflows/scripts/task_review_loop.py').read(), 'task_review_loop.py', 'exec', flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)"`).

Supports:
  - args["task_id"]: Task ID (e.g. "A02", "A03")
  - args["max_rounds"]: Max review rounds (default 3, must be >= 1)
  - args["mode"]: "dev_and_review" (default) or "review_only"
"""

import json


TASK_ID = str(args.get("task_id", "")).strip()
MAX_ROUNDS = int(args.get("max_rounds", 3))
MODE = str(args.get("mode", "dev_and_review")).strip()

if not TASK_ID:
    raise ValueError("args['task_id'] is required (e.g. 'A03').")
if MAX_ROUNDS < 1:
    raise ValueError("args['max_rounds'] must be >= 1.")
if MODE not in ("dev_and_review", "review_only"):
    raise ValueError("args['mode'] must be 'dev_and_review' or 'review_only'.")

REVIEW_SCHEMA = {
    "type": "object",
    "properties": {
        "decision": {"type": "string", "enum": ["APPROVED", "REQUEST_CHANGES", "BLOCKED"]},
        "summary": {"type": "string"},
        "files_checked": {"type": "array", "items": {"type": "string"}},
        "ac_results": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "ac": {"type": "string"},
                    "passed": {"type": "boolean"},
                    "evidence": {"type": "string"},
                },
                "required": ["ac", "passed", "evidence"],
            },
        },
        "findings": {"type": "array", "items": {"type": "string"}},
        "requires_owner_approval": {"type": "boolean"},
    },
    "required": [
        "decision",
        "summary",
        "files_checked",
        "ac_results",
        "findings",
        "requires_owner_approval",
    ],
}

DEV_PROMPT = (
    "You are the Developer Agent for Lich Viet. Read .agents/agents/developer.md, "
    "AGENTS.md, .agents/rules/*.md, docs/MASTER_DESIGN.md, docs/PLAN TASK.md, "
    "docs/project/workflow.md, docs/project/task-log.md, and the target file in TASK/. "
    "Execute ONLY the assigned Task ID, obey Design Gate G02, Docker-first, "
    "Next.js Full-stack + TypeScript + MySQL, never invent lunar data, never mark DONE yourself."
)

REV_PROMPT = (
    "You are the independent Reviewer Agent for Lich Viet. Read .agents/agents/reviewer.md, "
    "AGENTS.md, .agents/rules/*.md, docs/MASTER_DESIGN.md, docs/PLAN TASK.md, "
    "docs/project/workflow.md, and the target file in TASK/. "
    "Do NOT modify any files. Directly read changed files, inspect git status/git diff, "
    "verify every AC against source docs, and run independent tests if code/tests exist."
)


async def run_review_loop():
    reviewer = agent(REV_PROMPT, role=f"Reviewer ({TASK_ID})")
    developer = None if MODE == "review_only" else agent(DEV_PROMPT, role=f"Developer ({TASK_ID})")

    final_review = None
    dev_report = ""
    rounds_used = 0

    for round_idx in range(1, MAX_ROUNDS + 1):
        rounds_used = round_idx
        phase(f"{TASK_ID} — Round {round_idx}")
        if developer is not None:
            if round_idx == 1:
                dev_task_prompt = (
                    f"Execute Task {TASK_ID}. Check dependencies in docs/PLAN TASK.md and TASK/. "
                    "If blocked or missing required Product Owner approval/UI image, stop and report BLOCKED. "
                    "Otherwise implement the task deliverables, set status IN_REVIEW (not DONE), "
                    "and return a concise Vietnamese report with files changed and real verification evidence."
                )
            else:
                dev_task_prompt = (
                    f"Reviewer returned REQUEST_CHANGES for Task {TASK_ID} (Round {round_idx - 1}):\n"
                    f"{json.dumps(final_review, ensure_ascii=False, indent=2)}\n\n"
                    "Fix every finding without changing scope or weakening AC, re-verify, and return updated report."
                )
            dev_report = await developer(dev_task_prompt, schema={"type": "string"})
            log(f"[Developer Round {round_idx}] Done")

        rev_task_prompt = (
            f"Independently review Task {TASK_ID} (Round {round_idx}/{MAX_ROUNDS}). "
            f"Developer report (verify everything directly, do not trust blindly):\n{dev_report or '(review_only mode)'}\n\n"
            "Inspect the files directly, check git status/diff, verify compliance with MASTER_DESIGN.md, "
            "PLAN TASK.md, Docker-first, Next.js+TS+MySQL, no fake lunar data, no code before G02, "
            "and check every AC. Return JSON matching the schema."
        )
        final_review = await reviewer(rev_task_prompt, schema=REVIEW_SCHEMA)
        log(f"[Reviewer Round {round_idx}] Decision = {final_review['decision']}")

        if final_review["decision"] in ("APPROVED", "BLOCKED"):
            break

    result = {
        "task_id": TASK_ID,
        "rounds_used": rounds_used,
        "max_rounds": MAX_ROUNDS,
        "final_review": final_review,
        "developer_report": dev_report,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return result


await run_review_loop()
