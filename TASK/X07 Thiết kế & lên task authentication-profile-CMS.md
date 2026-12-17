# X07 — Thiết kế & lên task authentication/profile/CMS

## 1. Thông tin chung
- **Phase:** X — Backlog mở rộng sau MVP (11 task)
- **Mục tiêu Phase:** Các ý tưởng P1/P2/P3, không chạy tự động sau MVP.
- **Status:** `open`
- **Priority:** `P2` | **Size:** `M`
- **Depends on:** X06

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Authorization, session/token, user ownership, admin RBAC/audit, content draft/publish, privacy; tách stories FE/BE/test.
- **Đầu ra (Deliverables):** `docs/future/account-cms-plan.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Threat model + AC, access controls và PII retention.
- [ ] hiệu quả phụ thuộc backend approved.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Backlog Mở rộng:** Chỉ bắt đầu khi MVP đã hoàn tất (`R06` `done`) và Chủ dự án phê duyệt mở rộng scope mới.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
