---
name: lich-viet-qa-review
description: >-
  Use this skill when auditing code quality, running QA checks, verifying calendar
  fixtures, or checking release readiness for Lich Viet.
---

# Quy trình QA & Review — Lịch Việt

## Các bước kiểm tra bắt buộc
1. **Code Quality & Boundaries:**
   - Kiểm tra TypeScript strict (`typecheck`), `lint`, `format`.
   - Xác nhận `packages/calendar-engine` không phụ thuộc React/Next/network/`Date.now()`.
2. **Calendar Correctness:**
   - Chạy toàn bộ unit, property và independent fixture tests.
   - Kiểm tra các biên: tháng nhuận, ngày 29/30 âm lịch, 29/02 dương lịch, giao năm, rollover qua `00:00` giờ `Asia/Ho_Chi_Minh`.
   - Xác nhận `FR-07` không hiển thị dữ liệu giả khi thiếu nguồn (`unavailable`).
3. **UI, Responsive & Accessibility:**
   - Kiểm tra giao diện trên các mốc `360px`, `390px`, `768px`, `1024px`, `1440px` (không tràn ngang, không clipping).
   - Kiểm tra điều hướng bàn phím (Tab/Enter/Space/Escape), focus visible, `aria-label` cho ngày âm/lễ/hôm nay.
4. **SEO, Error & Security:**
   - Kiểm tra SSR HTML có nội dung chính khi tắt JS, canonical URL, 404 với ngày sai/vượt range, không lộ stack trace, không có secret.
5. **Báo cáo:** Tổng hợp kết quả thực tế (pass/fail/chưa kiểm tra) bằng tiếng Việt kèm rủi ro còn tồn đọng.
