# S07 — Thiết kế data model MVP không cần DB

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `done` (Reviewer Agent `APPROVED` ở vòng 1/3 — 2026-12-17)
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** S03,S05,S06

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Vẽ conceptual model cho SolarDate/LunarDate/DayInfo/MonthGrid/YearOverview/HolidayRule/Occurrence/RuleSource/RuleVersion; thiết kế schema file dữ liệu và provenance.
- **Đầu ra (Deliverables):** `docs/design/data-model.md; docs/design/data-dictionary.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [x] Có data dictionary field/type/range/required/example/constraint/source.
- [x] contract không trộn timestamp và civil date.
- [x] file tĩnh hợp lệ và version hóa được.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `done` (2026-12-17)
- **Vòng 1/3 (Reviewer `50fa8e47`):** `APPROVED` — xác nhận đạt 3/3 AC, conceptual ER model đầy đủ, 23 bảng Data Dictionary 7 cột + 7 quy tắc toàn vẹn `IR-01`–`IR-07`, tách bạch Civil Date vs Timestamp, 3 JSON Schema Draft 2020-12 validate PASS (`jsonschema 4.23.0`), 27/27 links hợp lệ, không code/DB trước `G02`. *(Minor non-blocking: materialize `holiday-override.schema.json` và `cultural-rules.schema.json` ở `F03`.)*
- **Đầu ra & Bằng chứng:** [docs/design/data-model.md](../docs/design/data-model.md) (601 dòng), [docs/design/data-dictionary.md](../docs/design/data-dictionary.md) (359 dòng), [docs/project/task-log.md](../docs/project/task-log.md)
