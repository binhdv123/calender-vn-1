# S01 — Khảo sát nguồn lịch âm Việt Nam và license

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `inprogress` (`IN_PROGRESS`)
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
- [ ] Có link/tài liệu gốc, ngày kiểm tra, license và matrix trade-off.
- [ ] không chọn thư viện chỉ vì tên hay round-trip.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
