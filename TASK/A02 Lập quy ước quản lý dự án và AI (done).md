# A02 — Lập quy ước quản lý dự án và AI

## 1. Thông tin chung
- **Phase:** A — Khởi động & Requirement (4 task)
- **Mục tiêu Phase:** Chốt phạm vi, quy định AI và các yêu cầu kiểm thử được.
- **Status:** `done` (Reviewer Agent `APPROVED` ở vòng 2/3 — 2026-12-17)
- **Priority:** `P0` | **Size:** `S`
- **Depends on:** A01 (`done`)

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Tạo hướng dẫn tiếng Việt cho Antigravity theo mô hình **Multi-Agent Development với AI Review tự động** (Developer Agent + Reviewer Agent context độc lập; vòng lặp `TODO → IN_PROGRESS → IN_REVIEW → APPROVED / REQUEST_CHANGES → DONE` tối đa 3 vòng), quy ước đọc docs, lập kế hoạch, chờ duyệt Gate, test/review độc lập, bảo mật, Docker-first, Next.js Full-stack + TypeScript + MySQL; quy ước Task ID (`TASK/`), nhánh Git và đề xuất Dynamic Workflow tái sử dụng.
- **Đầu ra (Deliverables):**
  - `AGENTS.md`
  - `docs/project/workflow.md`
  - `docs/PLAN TASK.md` (cập nhật quy trình Multi-Agent, giữ nguyên task ID, dependency và gate)
  - `.agents/agents/developer.md` & `.agents/agents/reviewer.md`
  - `.agents/workflows/04-multi-agent-review-loop.md` & `.agents/workflows/scripts/task_review_loop.py`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [x] AI không tự code ngoài scope và không viết production code trước `G02`.
- [x] Có rule cấm bịa dữ liệu lịch, cấm bỏ test, cấm sửa AC để hợp thức hóa lỗi và cấm đánh dấu `DONE` khi chưa có kết quả review độc lập.
- [x] Thiết lập rõ Developer Agent và Reviewer Agent với context độc lập (Reviewer không sửa implementation, Developer không tự duyệt; tối đa 3 vòng `REQUEST_CHANGES`).
- [x] Có quy ước Task ID, trạng thái `TASK/`, nhánh Git và Dynamic Workflow tái sử dụng trong Antigravity.
- [x] Giữ nguyên toàn bộ mã task (`A01`–`X11`), dependency và các review gate bắt buộc của Chủ dự án trong `docs/PLAN TASK.md`.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/spec/workflow tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `done` (2026-12-17)
- **Vòng 1/3 (Reviewer `lich-viet-reviewer`):** `REQUEST_CHANGES` — phát hiện lỗi `py_compile` với top-level `await` ở `task_review_loop.py`, thiếu validate `MAX_ROUNDS < 1`, và ghi chú `TASK/README.md` chưa đồng bộ `IN_REVIEW`.
- **Vòng 2/3 (Reviewer `lich-viet-reviewer`):** `APPROVED` — xác nhận tất cả 5 AC đạt, `compile(..., ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)` trả về `OK`, giữ nguyên 91/91 task ID/dependency/gate trong `docs/PLAN TASK.md`, chưa có code production trước `G02`.
- **Bằng chứng:** [AGENTS.md](../AGENTS.md), [docs/project/workflow.md](../docs/project/workflow.md), [docs/project/task-log.md](../docs/project/task-log.md), [.agents/workflows/scripts/task_review_loop.py](../.agents/workflows/scripts/task_review_loop.py)
