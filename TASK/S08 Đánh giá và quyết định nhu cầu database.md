# S08 — Đánh giá và quyết định nhu cầu database

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `inprogress` (`IN_REVIEW`)
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** S06,S07

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Phân loại dữ liệu calculated, reference, content, user state; so sánh source-controlled files, SQLite, PostgreSQL; đánh giá chi phí vận hành, SEO, backup, update, mô hình future.
- **Đầu ra (Deliverables):** `docs/adr/ADR-DB-001.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [x] ADR nêu lựa chọn, điều kiện kích hoạt DB, impact bảo mật, cách chuyển đổi. Default đề xuất MVP stateless.
- [ ] chờ chủ dự án duyệt.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `IN_REVIEW` (2026-12-17) — Developer đã hoàn thiện [docs/adr/ADR-DB-001.md](../docs/adr/ADR-DB-001.md) (trạng thái `Proposed`, chưa tự duyệt Gate `S08`), bàn giao Reviewer Agent kiểm định độc lập trước khi trình Chủ dự án phê duyệt.
- **Đầu ra:** [docs/adr/ADR-DB-001.md](../docs/adr/ADR-DB-001.md)
