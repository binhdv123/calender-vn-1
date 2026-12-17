# S02 — Chốt phạm vi năm, timezone và nguyên tắc ngày dân dụng

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `inprogress` (`IN_REVIEW`)
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** S01

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Đề xuất range dương/âm thực tế, quy ước UTC+7/Asia/Ho_Chi_Minh, giờ hiện tại, Gregorian, biên lịch sử, tháng nhuận; ghi phương pháp đã chọn và nguyên nhân.
- **Đầu ra (Deliverables):** `docs/adr/ADR-005-006-007.md; docs/03-calendar-rules.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Có range phát hành được đề xuất dựa trên dữ liệu, xử lý lunar year lệch biên.
- [ ] ghi rõ quyết định cần duyệt, không tuyên bố 1900–2100 đã đúng.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `IN_REVIEW` (2026-12-17 — Developer Agent hoàn thành deliverables và bàn giao Reviewer Agent độc lập kiểm tra; chưa tự duyệt `DONE`).
- **Đầu ra đã tạo:**
  - [docs/adr/ADR-005-006-007.md](../docs/adr/ADR-005-006-007.md)
  - [docs/03-calendar-rules.md](../docs/03-calendar-rules.md)
- **Tóm tắt đối chiếu AC:**
  - AC-1: Đề xuất dải phát hành dựa trên nguồn dữ liệu (`1901–2100` khớp 2 nguồn tự động NASA + HKO làm Phương án A ưu tiên; Phương án B `1900–2100` và Phương án C `1976–2100` để lựa chọn), kèm cơ chế xử lý `lunar year` lệch biên (`Solar-Bounded Range + Astronomical Buffer ±2 năm âm`, trả `OUT_OF_SUPPORTED_RANGE` khi `lunarToSolar` vượt biên dương).
  - AC-2: Phân tách rõ phần đã `Accepted` tại `A01` với các quyết định `Proposed`/`TBD` (`D-S02-01` đến `D-S02-05`) chờ Chủ dự án duyệt tại `S15`/`G02`; khẳng định tường minh không tuyên bố `1900–2100` đã đúng trước `C03`–`C05` & `Q01`.
