# A03 — Phân tích yêu cầu chi tiết và ma trận truy vết

## 1. Thông tin chung
- **Phase:** A — Khởi động & Requirement (4 task)
- **Mục tiêu Phase:** Chốt phạm vi, quy định AI và các yêu cầu kiểm thử được.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** A01

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Chuẩn hóa FR/AC từ Master Design, xác định input/output, trạng thái, edge case, loại yêu cầu dữ liệu; liên kết SCR/TC/NFR; ghi câu hỏi TBD.
- **Đầu ra (Deliverables):** `docs/requirements/traceability.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Mỗi FR P0 có AC kiểm thử được.
- [ ] FR-07 có gate nguồn dữ liệu.
- [ ] không bỏ sót màn hình.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
