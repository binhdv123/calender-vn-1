# S04 — Đặc tả Can Chi, tiết khí và giờ hoàng đạo

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `done` (Reviewer Agent `APPROVED` ở vòng 1/3 — 2026-12-17)
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** S01,S02

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Xác định quy ước chuyển năm/tháng/ngày và lịch pháp, mô hình thời điểm tiết khí, cách xử lý giờ Tý qua nửa đêm; nguồn và rule version riêng.
- **Đầu ra (Deliverables):** `docs/design/cultural-rules.md; docs/adr/ADR-008.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [x] Có bộ quy tắc được xác minh hoặc trạng thái TBD/blocked, test plan, disclaimer.
- [x] nếu chưa đủ thì thiết kế unavailable, chủ dự án duyệt phạm vi FR-07.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `done` (2026-12-17)
- **Vòng 1/3 (Reviewer `afd7067a`):** `APPROVED` — xác nhận đạt 2/2 AC, đặc tả 2 hệ Can Chi tách bạch, 24 tiết khí (`astronomy-engine` MIT + HKO Open Data, loại AstroPixels All rights reserved), 12 giờ Hoàng đạo/Hắc đạo 13 segment không overlap, `CulturalInfo<T>` mặc định `unavailable`, disclaimer bắt buộc, kế hoạch `C07`–`C09`, và 4 quyết định `D-S04-01`..`D-S04-04` chờ duyệt tại `S15`/`G02`. *(Minor non-blocking: đồng bộ 4 optional fields trên `SolarTermInfo`/`HourRange` vào `calendar-engine.md`/`interfaces.md` ở `S11`.)*
- **Đầu ra & Bằng chứng:** [docs/design/cultural-rules.md](../docs/design/cultural-rules.md) (321 dòng), [docs/adr/ADR-008.md](../docs/adr/ADR-008.md) (91 dòng), [docs/project/task-log.md](../docs/project/task-log.md)
