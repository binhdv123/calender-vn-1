# R01 — Chốt hosting, domain, CI/CD và budget

## 1. Thông tin chung
- **Phase:** R — Staging, Deploy & Operations (6 task)
- **Mục tiêu Phase:** Chốt hosting và ngân sách, staging, UAT, release, vận hành.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** G02,S14

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** So sánh managed hosting/VPS, HTTPS, CDN, build/deploy, chi phí dự kiến cần xác minh; secrets/access, staging/prod, backup/rollback.
- **Đầu ra (Deliverables):** `docs/adr/ADR-013.md; docs/deploy/hosting-plan.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Chủ dự án chọn.
- [ ] không tạo tài nguyên tính phí hay mua domain tự động.
- [ ] kế hoạch release approved.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Dev/QA:** Chỉ thực hiện khi `G02` (Design Gate) đã `done`; chạy kiểm tra thật (`typecheck`, `lint`, `test`, `build`) và đính kèm bằng chứng trước khi chuyển `done`.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
