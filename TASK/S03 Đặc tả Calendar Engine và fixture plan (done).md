# S03 — Đặc tả Calendar Engine và fixture plan

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `done` (Reviewer Agent `APPROVED` ở vòng 1/3 — 2026-12-17)
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** S02

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Tách solar/lunar/astronomy/Can Chi/solar terms/holidays; xác định inputs, outputs, Result/errors, dependency, version quy tắc; thiết kế golden fixtures và property tests.
- **Đầu ra (Deliverables):** `docs/design/calendar-engine.md; docs/research/fixture-manifest.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [x] API nội bộ, model ngày âm có isLeapMonth rõ.
- [x] từng ca biên và nguồn expected result độc lập được mô tả.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `done` (2026-12-17)
- **Vòng 1/3 (Reviewer `adbcbbf7`):** `APPROVED` — xác nhận đạt 2/2 AC, tách 11 module thuần TypeScript theo DAG, model `LunarDate` bắt buộc `isLeapMonth: boolean` (cấm `month = 13`), `Result<T>` 5 mã lỗi, kế hoạch đối chiếu 3 lớp & 8 nhóm ca biên, không code trước `G02`. *(Minor non-blocking: đồng bộ nhãn `pending-verification` / `TBD_AT_C03` tại `C03`).*
- **Đầu ra & Bằng chứng:** [docs/design/calendar-engine.md](../docs/design/calendar-engine.md) (538 dòng), [docs/research/fixture-manifest.md](../docs/research/fixture-manifest.md) (197 dòng), [docs/project/task-log.md](../docs/project/task-log.md)
