# G01 — Thiết kế test plan và ma trận nghiệm thu

## 1. Thông tin chung
- **Phase:** G — Design Gate & Test Plan (2 task)
- **Mục tiêu Phase:** Chốt QA plan và phê duyệt thiết kế.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** S15,U13

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Map FR/AC/NFR với fixture, unit/integration/E2E/SEO/QA, môi trường, timezone, viewport và tiêu chí pass; định nghĩa severity và evidence.
- **Đầu ra (Deliverables):** `docs/04-testing-and-release.md; docs/test/traceability.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Mỗi P0 có test có expected result.
- [ ] fixture nguồn độc lập.
- [ ] trường hợp P0 có điều kiện rõ.
- [ ] test plan được review.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
