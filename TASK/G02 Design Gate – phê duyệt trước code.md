# G02 — Design Gate – phê duyệt trước code

## 1. Thông tin chung
- **Phase:** G — Design Gate & Test Plan (2 task)
- **Mục tiêu Phase:** Chốt QA plan và phê duyệt thiết kế.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `S`
- **Depends on:** A04,S15,U13,G01

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Đối chiếu Design Gate checklist trong Master Design, ADR và thiết kế DB; chốt scope/range/nguồn/culture/tech/visuals; xác nhận DB chỉ future hoặc branch triển khai.
- **Đầu ra (Deliverables):** `docs/reviews/design-gate.md; docs/project/decision-log.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Có lời duyệt rõ của chủ dự án, accepted scope và blocked/deferred list. Không chạy task F trở đi nếu chưa được phép.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
