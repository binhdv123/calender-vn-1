# S01 — Khảo sát nguồn lịch âm Việt Nam và license

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `done` (Reviewer Agent `APPROVED` ở vòng 1/3 — 2026-12-17)
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** A03,A04

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** So sánh thuật toán, thư viện, bảng tra và hybrid; xác minh nguồn, quyền sử dụng, giới hạn dữ liệu, quy ước Việt Nam; lập phương án đối chiếu độc lập.
- **Đầu ra (Deliverables):** `docs/research/lunar-calendar-sources.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [x] Có link/tài liệu gốc, ngày kiểm tra, license và matrix trade-off.
- [x] không chọn thư viện chỉ vì tên hay round-trip.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `done` (2026-12-17)
- **Vòng 1/3 (Reviewer `78a32666`):** `APPROVED` — xác nhận đạt 2/2 AC, ngày kiểm tra `2026-12-17`, link/license gốc xác minh qua `search_web`, loại bỏ `lunar-typescript` (UTC+8) & repo thiếu license, đề xuất Hybrid + đối chiếu 3 lớp ở trạng thái `Proposed`, không có code trước `G02`.
- **Đầu ra & Bằng chứng:** [docs/research/lunar-calendar-sources.md](../docs/research/lunar-calendar-sources.md) (132 dòng), [docs/project/task-log.md](../docs/project/task-log.md)
