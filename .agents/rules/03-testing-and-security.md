---
trigger: always_on
description: Testing, accessibility, SEO, and security rules for Lich Viet.
---

# Testing, Accessibility & Security Rules — Lịch Việt

## 1. Testing Requirements
- **Mỗi business rule phải có test:** Validate ngày hợp lệ/không hợp lệ, năm nhuận dương lịch, tháng nhuận âm lịch, giao năm, biên `minSolarYear`/`maxSolarYear`, và clock `Asia/Ho_Chi_Minh` qua nửa đêm.
- **Independent Fixtures:** Thuật toán âm lịch và Can Chi/tiết khí phải được kiểm chứng bằng bộ fixture độc lập có nguồn (`docs/CALENDAR_RULES.md`), không chỉ test round-trip bằng chính thuật toán đó.
- **Mục tiêu Engine Coverage:** ≥ 95% line/branch (ưu tiên edge cases thực tế, không viết test vô nghĩa).
- **UI & E2E:** Kiểm tra responsive tại `360px`, `390px`, `768px`, `1024px`, `1440px` (không tràn ngang), keyboard navigation, và SSR HTML không cần JS cho nội dung lõi.

## 2. Security, Privacy & SEO
- **Không commit secrets:** `.env` không bao giờ vào git; chỉ dùng `.env.example` với tên biến.
- **Validate mọi input/URL:** Từ chối path ngày sai định dạng hoặc vượt phạm vi hỗ trợ bằng 404/validation rõ ràng.
- **Không lộ stack trace** ở production khi engine/server lỗi.
- **SEO trung thực:** Chỉ index URL canonical hợp lệ; không tạo structured data giả hoặc bài SEO rỗng; không thu thập PII không cần thiết ở MVP.
