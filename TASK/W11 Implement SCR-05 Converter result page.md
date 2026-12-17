# W11 — Implement SCR-05 Converter result page

## 1. Thông tin chung
- **Phase:** W — Web Implementation (15 task)
- **Mục tiêu Phase:** Triển khai UI từng màn hình, shared components, SEO và security.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** W10,W03

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Gọi engine cùng contract, render result, copy, link lịch ngày, region announce, methodology note.
- **Đầu ra (Deliverables):** `apps/web/src/app/doi-ngay-am-duong/page.tsx; features/converter/result/`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] AC-05 round-trip fixtures, links/copy đúng, result không fake.
- [ ] touch/keyboard và responsive pass.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Dev/QA:** Chỉ thực hiện khi `G02` (Design Gate) đã `done`; chạy kiểm tra thật (`typecheck`, `lint`, `test`, `build`) và đính kèm bằng chứng trước khi chuyển `done`.

## 5. Yêu cầu Tài nguyên UI/UX trước khi Code
- **Mockup / Design phụ thuộc:** Cần có thiết kế và ảnh mockup đã duyệt từ **U08 (SCR-05 Đổi ngày - validation & kết quả)**.
- **Hành động bắt buộc:** Khi bắt đầu task này, nếu chưa có ảnh/mockup hoặc asset đã duyệt từ Chủ dự án, **AI phải dừng lại hỏi Chủ dự án cung cấp/xác nhận** trước khi viết UI code.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
