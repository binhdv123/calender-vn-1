# F04 — Thiết lập môi trường và rule AI triển khai

## 1. Thông tin chung
- **Phase:** F — Foundation / Project Setup (4 task)
- **Mục tiêu Phase:** Khởi tạo project, tooling, test, CI và source manifest.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `S`
- **Depends on:** F01,F02

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Cập nhật quy ước sau Design Gate, lệnh test thật, code boundaries, branch per task, ghi evidence, cách dùng /plan nếu hỗ trợ; bảo vệ credentials.
- **Đầu ra (Deliverables):** `AGENTS.md; docs/project/commands.md; docs/project/task-log.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] AI đọc đúng docs.
- [ ] mọi task có reporting format.
- [ ] không ghi secret hoặc tự deploy.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Dev/QA:** Chỉ thực hiện khi `G02` (Design Gate) đã `done`; chạy kiểm tra thật (`typecheck`, `lint`, `test`, `build`) và đính kèm bằng chứng trước khi chuyển `done`.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
