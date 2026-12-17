# Task Log — Lịch Việt

Ghi nhận tiến độ, bằng chứng kiểm tra và kết quả nghiệm thu từng task theo [PLAN TASK.md](../PLAN%20TASK.md).

| Task ID | Tiêu đề | Status | Ngày cập nhật | Đầu ra & Bằng chứng | Ghi chú nghiệm thu |
|---|---|---|---|---|---|
| `A01` | Chốt phạm vi MVP và mục tiêu sản phẩm | `DONE` | 2026-12-17 | [docs/00-product-brief.md](../00-product-brief.md) | Chủ dự án duyệt phạm vi MVP kèm 11 điều chỉnh (giữ tên Lịch Việt, mục tiêu 1900–2100 chỉ công bố phần đã kiểm chứng, FR-07 `P0*`, việc nên làm/kiêng kỵ & Dark Mode sang `P1`, tuần bắt đầu Thứ Hai, Next.js + TS + MySQL đã chốt, `/api/v1` phục vụ web thuộc MVP, bổ sung `AC-01` qua nửa đêm VN & `AC-05` fixture độc lập). |
| `A02` | Lập quy ước quản lý dự án và AI | `DONE` | 2026-12-17 | [AGENTS.md](../../AGENTS.md), [docs/project/workflow.md](./workflow.md), [docs/PLAN TASK.md](../PLAN%20TASK.md), [.agents/agents/](../../.agents/agents/), [.agents/workflows/scripts/task_review_loop.py](../../.agents/workflows/scripts/task_review_loop.py) | Reviewer Agent độc lập (`lich-viet-reviewer`) kiểm tra 2 vòng: Vòng 1 `REQUEST_CHANGES` (sửa `task_review_loop.py` + `MAX_ROUNDS < 1` + `TASK/README.md`), Vòng 2 `APPROVED` (`compile` với `ast.PyCF_ALLOW_TOP_LEVEL_AWAIT` pass, giữ nguyên 91/91 task ID/dependency/gate). |
| `A03` | Phân tích yêu cầu chi tiết và ma trận truy vết | `DONE` | 2026-12-17 | [docs/requirements/traceability.md](../requirements/traceability.md) | Reviewer Agent độc lập kiểm tra vòng 1/3 `APPROVED`: đạt 3/3 AC, bao phủ đủ `FR-01`–`FR-16`, `SCR-00`–`SCR-11`, `NFR-01`–`NFR-14`, `TC-001`–`TC-023`, `UX-F01`–`UX-F08`, có Gate `FR-07` và `TBD-01`–`TBD-10`. |
