# Project: Lich Viet

## Project Instructions
- Read docs/MASTER_DESIGN.md before starting any task.
- Follow the approved System Design and UI/UX Design.
- Web-first. Do not develop native mobile applications.
- Do not implement features outside the approved MVP.
- Do not invent lunar calendar data.

## Development Rules
- Use TypeScript strict mode.
- Keep Calendar Engine independent of the UI framework.
- Follow separation of concerns.
- Avoid unnecessary dependencies.
- Never commit secrets.
- Write tests for every business rule.

## Workflow
1. Analyze requirements.
2. Create an implementation plan.
3. Wait for approval.
4. Implement.
5. Run tests.
6. Review changes.
7. Update documentation.

## Reporting
- Describe changed files.
- Report actual test results.
- Identify risks and unresolved issues.
- Communicate with the project owner in Vietnamese.

## Task & Evidence Rules
- Follow the Multi-Agent Development & AI Review workflow in `docs/project/workflow.md` and task specs in `TASK/` and `docs/PLAN TASK.md`.
- Work on one Task ID at a time (`A01`–`X11`); keep status in `TASK/` (`open`, `inprogress`, `<ID> <Title> (done).md`), `docs/PLAN TASK.md`, and `docs/project/task-log.md` in sync.
- **Stack & Environment:** Strictly follow `docs/MASTER_DESIGN.md` (v1.2: Next.js Full-stack + TypeScript strict + MySQL + Prisma), `docs/PLAN TASK.md`, and Docker-first development. Do not change scope, invent lunar calendar data, skip tests, or weaken AC to hide bugs.
- **Multi-Agent Separation & Review Loop:**
  - Flow: `TODO` → `IN_PROGRESS` → `IN_REVIEW` → `APPROVED` or `REQUEST_CHANGES` (max 3 review rounds; escalate to Project Owner if unresolved or `BLOCKED`) → `DONE`.
  - **Developer Agent** executes the task, writes report and evidence, and must NOT self-approve or mark `DONE`.
  - **Reviewer Agent** runs in an independent context, directly inspects files, `git diff`, source docs (`MASTER_DESIGN.md`, `PLAN TASK.md`), AC, and runs independent tests when applicable; Reviewer must NOT edit implementation files.
  - **Coordinator** marks a task `DONE` and updates `task-log.md` ONLY after Reviewer `APPROVED`, automatically advances to the next eligible task within the approved phase when dependencies are satisfied and no Product Owner gate/approval is triggered, and produces a Phase Summary Report (`docs/reviews/phase-<X>-summary.md`) at the end of each phase.
- **Mandatory Project Owner Approval Gates:** Do not write production code or create a real database before Design Gate `G02`. Changes to MVP scope, architecture, UI Design System, `G02`, production deployment, destructive data operations, or paid services/costs require explicit Project Owner approval.
- Never mark any task `done` without independent verification evidence.
