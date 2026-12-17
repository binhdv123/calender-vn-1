# A04 — Chốt release policy và câu hỏi mở

## 1. Thông tin chung
- **Phase:** A — Khởi động & Requirement (4 task)
- **Mục tiêu Phase:** Chốt phạm vi, quy định AI và các yêu cầu kiểm thử được.
- **Status:** `done` (Chủ dự án đã duyệt Exit Gate `A04` & Reviewer Agent `APPROVED` — 2026-12-17)
- **Priority:** `P0` | **Size:** `S`
- **Depends on:** A01,A03

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Xác nhận scope, tên tạm, mốc review, quy tắc xử lý thiếu dữ liệu FR-07, chính sách nội dung dân gian, phạm vi P1/P2.
- **Đầu ra (Deliverables):** `docs/adr/ADR-001-002-016.md; docs/project/decision-log.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [x] Định rõ phần nào Accepted/Proposed/TBD.
- [x] không tự mặc định approve.
- [x] các blockers có owner.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `done` (2026-12-17)
- **Phê duyệt Chủ dự án:** Đã duyệt Exit Gate `A04` với 7 quyết định (`ADR-016` Phương án A, tách `DATA-CORE`/`DATA-CULT`, SEO chọn lọc, tên `Lịch Việt`, email hỗ trợ, `VPS + Docker + Nginx` + Docker-first, Next.js + TS + MySQL).
- **Xác nhận Reviewer Agent (`fd5592e1`):** `APPROVED` — đạt 3/3 AC, đồng bộ nhất quán giữa ADR, decision log, task log và báo cáo Phase A.
- **Đầu ra & Bằng chứng:**
  - [docs/adr/ADR-001-002-016.md](../docs/adr/ADR-001-002-016.md)
  - [docs/project/decision-log.md](../docs/project/decision-log.md)
  - [docs/reviews/phase-A-summary.md](../docs/reviews/phase-A-summary.md)
