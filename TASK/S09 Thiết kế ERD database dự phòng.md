# S09 — Thiết kế ERD database dự phòng

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** S07,S08

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Thiết kế logical ERD cho rule_sources, rule_versions, holiday/content rules nếu CMS, articles, users, user_settings, reminders, devices, notifications, audit_logs nếu mở rộng. Chỉ rõ cardinality, PK/FK, ownership, lifecycle và bảng thuộc phase nào.
- **Đầu ra (Deliverables):** `docs/design/database-erd.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] ERD có quan hệ, không lưu tất cả lịch ngày nếu không cần.
- [ ] distinction MVP files vs future DB.
- [ ] không tạo migration.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
