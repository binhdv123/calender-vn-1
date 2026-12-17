---
name: lich-viet-design-review
description: >-
  Use this skill when designing or reviewing System Design, Calendar Rules, ADRs,
  or UI/UX Design documents for Lich Viet before the Design Gate is approved.
---

# Quy trình Thiết kế & Review — Lịch Việt (Design Phase)

## Khi nào sử dụng
Kích hoạt khi thực hiện các công việc thuộc Giai đoạn 0 (`DESIGN-01` đến `DESIGN-06`): hoàn thiện `docs/SYSTEM_DESIGN.md`, `docs/CALENDAR_RULES.md`, `docs/UI_UX_DESIGN.md`, hoặc lập ADR trong `docs/adr/`.

## Các bước thực hiện
1. **Đọc tài liệu gốc:** Đọc `docs/MASTER_DESIGN.md` và `AGENTS.md` để nắm rõ phạm vi P0/P1, out-of-scope và các câu hỏi mở (Mục 19).
2. **Kiểm tra phân biệt dữ liệu:** Phân tách rõ dữ liệu lịch xác minh (dương/âm/thứ/tiết khí/lễ) và nội dung dân gian tham khảo (`CulturalInfo<T>`). Không bịa ngày âm hay Can Chi minh họa nếu chưa có fixture; nếu dùng ví dụ trong wireframe, gắn nhãn `"Minh họa"`.
3. **Lập ADR cho quyết định quan trọng:** Sử dụng `docs/adr/000-template.md` (*Context → Options → Decision → Consequences → Validation*). Để trạng thái `Proposed` cho tới khi chủ dự án duyệt.
4. **Đối chiếu Design Gate:** Kiểm tra checklist Mục 23 của `docs/MASTER_DESIGN.md`.
5. **Báo cáo bằng tiếng Việt:** Nêu rõ các file đã cập nhật, các giả định (assumptions), rủi ro và danh sách câu hỏi/quyết định cần chủ dự án phê duyệt trước khi bắt đầu code.
