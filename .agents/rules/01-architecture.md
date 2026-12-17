---
trigger: always_on
description: Architecture, dependency boundaries, and MVP scope rules for Lich Viet.
---

# Architecture & Scope Rules — Lịch Việt

## 1. Scope Guardrails
- **Web-first responsive:** Chỉ phát triển ứng dụng web responsive (`apps/web`). Không tạo native mobile app (Android/iOS).
- **Đúng bản chất sản phẩm:** Lịch Vạn Niên Việt Nam (tra cứu âm/dương, Can Chi, tiết khí, ngày lễ). Không biến thành app quản lý task, meeting, habit hay todo.
- **Tôn trọng MVP:** Không tự ý triển khai tính năng P1/P2/P3 (xem ngày tốt chi tiết, văn khấn, tài khoản, backend/DB/Redis, AI chat) khi chưa có quyết định phê duyệt.
- **Không tạo link/menu rỗng:** Menu và điều hướng chỉ trỏ tới các màn hình đã hoạt động.

## 2. Module Boundaries & Dependency Direction
- **Hướng phụ thuộc bắt buộc:** `apps/web` → `packages/calendar-engine`.
- **Calendar Engine độc lập:** `packages/calendar-engine` KHÔNG được import React, Next.js, DOM/browser APIs, database, network fetch, hay dùng `Date.now()` / timezone mặc định của máy trong các hàm tính toán thuần.
- **Separation of Concerns:**
  - *Route/Controller:* Parse URL, validate input, điều hướng, HTTP status (404/redirect), metadata SEO — không viết thuật toán lịch.
  - *Feature layer:* Tổ hợp view model, logic UX — không hardcode dữ liệu lịch thay cho engine.
  - *UI component:* Render, interaction, accessibility — không tự tính âm lịch hay Can Chi.
  - *Clock adapter (Web):* Lấy ngày hiện tại theo `Asia/Ho_Chi_Minh` rồi truyền `SolarDate` vào Engine.
