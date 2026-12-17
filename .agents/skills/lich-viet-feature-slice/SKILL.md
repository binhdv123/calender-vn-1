---
name: lich-viet-feature-slice
description: >-
  Use this skill when implementing a vertical slice or MVP feature (FR-01 to FR-07)
  in Lich Viet after the Design Gate has been approved.
---

# Quy trình Triển khai Vertical Slice — Lịch Việt

## Điều kiện tiên quyết
- Design Gate đã được chủ dự án phê duyệt (có `docs/SYSTEM_DESIGN.md`, `docs/CALENDAR_RULES.md`, `docs/UI_UX_DESIGN.md` và các ADR liên quan ở trạng thái `Accepted`).

## Các bước thực hiện (theo `AGENTS.md`)
1. **Analyze requirements:** Đọc FR/AC tương ứng trong `docs/MASTER_DESIGN.md` và thiết kế trong `docs/SYSTEM_DESIGN.md`, `docs/UI_UX_DESIGN.md`.
2. **Create implementation plan:** Liệt kê mục tiêu, AC, danh sách file dự kiến thay đổi (tách riêng `packages/calendar-engine` và `apps/web`), test cases cần viết.
3. **Wait for approval:** Trình bày kế hoạch ngắn gọn bằng tiếng Việt và chờ chủ dự án duyệt trước khi sửa code.
4. **Implement:**
   - Triển khai logic thuần và `Result<T>` trong `packages/calendar-engine` trước (không import React/Next).
   - Triển khai route, feature, UI component trong `apps/web` theo đúng tokens và accessibility (WCAG 2.2 AA).
5. **Run tests:** Chạy unit/fixture tests của engine, typecheck, lint và build/E2E cho slice vừa làm.
6. **Review changes & Update docs:** Kiểm tra import boundaries, không có secrets/mock giả; cập nhật `docs/TASKS.md` và ADR nếu có thay đổi nhỏ.
7. **Report in Vietnamese:** Báo cáo file đã sửa, kết quả test thực tế (không suy đoán), rủi ro và bước tiếp theo.
