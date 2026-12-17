# S05 — Thiết kế nguồn dữ liệu ngày lễ, quy tắc và cập nhật

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `done` (Reviewer Agent `APPROVED` ở vòng 1/3 — 2026-12-17)
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** S01,S02

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Phân nhóm lễ chính thức, kỷ niệm, truyền thống; rule dương/âm, tháng nhuận, override theo năm, sort/dedup; tách ngày kỷ niệm với nghỉ thực tế.
- **Đầu ra (Deliverables):** `docs/design/holiday-rules.md; docs/adr/ADR-014.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [x] Schema + ví dụ minh họa có nhãn, nguồn/license, lifecycle draft/published, cách sửa và version hóa.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `done` (2026-12-17)
- **Vòng 1/3 (Reviewer `f47e67be`):** `APPROVED` — xác nhận đạt 100% AC, tách `public-holiday` / `commemoration` / `tradition`, không suy đoán lịch nghỉ bù, schema TS/JSON hợp lệ (4/4 JSON blocks pass), vòng đời `draft`/`published`/`retired`, override & rollback `active_rule_version`, đối chiếu pháp lý (`chinhphu.vn`). *(Minor non-blocking: đồng bộ `license` vs `licenseUrl` và `ruleKey` từ `add-day-off` khi làm `S07`/`S11`.)*
- **Đầu ra & Bằng chứng:** [docs/design/holiday-rules.md](../docs/design/holiday-rules.md) (511 dòng), [docs/adr/ADR-014.md](../docs/adr/ADR-014.md) (78 dòng), [docs/project/task-log.md](../docs/project/task-log.md)
