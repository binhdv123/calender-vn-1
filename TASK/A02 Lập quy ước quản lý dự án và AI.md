# A02 — Lập quy ước quản lý dự án và AI

## 1. Thông tin chung
- **Phase:** A — Khởi động & Requirement (4 task)
- **Mục tiêu Phase:** Chốt phạm vi, quy định AI và các yêu cầu kiểm thử được.
- **Status:** `inprogress`
- **Priority:** `P0` | **Size:** `S`
- **Depends on:** A01

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Tạo hướng dẫn tiếng Việt cho Antigravity: đọc docs, lập kế hoạch, chờ duyệt, thực hiện task, test/review, bảo mật; quy ước task ID và nhánh Git.
- **Đầu ra (Deliverables):** `AGENTS.md; docs/project/workflow.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] AI không tự code ngoài scope.
- [ ] có rule cấm bịa dữ liệu lịch và cấm đánh dấu Done khi chưa có evidence.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `inprogress` (2026-12-17)
- **Ghi chú:** Đã lập kế hoạch thực hiện `A02` (`AGENTS.md`, `docs/project/workflow.md`) và đang chờ Chủ dự án duyệt.
