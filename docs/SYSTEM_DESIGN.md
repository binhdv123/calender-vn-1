# System Design — Lịch Việt

> **Trạng thái:** Draft — Chưa phê duyệt (Design Phase)  
> **Tham chiếu:** [MASTER_DESIGN.md](./MASTER_DESIGN.md) (Phần B — System Design, Mục 20)

## 1. Mục tiêu & Phạm vi
- Tóm tắt mục tiêu P0/P1, out-of-scope và các giả định (assumptions).

## 2. Kiến trúc tổng thể
- Context diagram, Component diagram, Deployment diagram.
- Module boundaries và dependency direction (`apps/web` → `packages/calendar-engine`).

## 3. Calendar Engine Architecture
- Data contracts (`SolarDate`, `LunarDate`, `DayInfo`, `CulturalInfo`, `Result<T>`).
- Public API và xử lý lỗi.

## 4. Routing, Render, State & Cache Strategy
- Route contracts (`/`, `/lich-ngay/[date]`, `/lich-thang/[year]/[month]`, `/lich-nam/[year]`, `/doi-ngay-am-duong`, `/ngay-le`).
- Chiến lược render (SSR/SSG/ISR) và xử lý rollover qua nửa đêm theo giờ `Asia/Ho_Chi_Minh`.

## 5. Security, SEO, Observability & NFR
- Input validation, headers, canonical/sitemap/robots, logging và metrics.

## 6. Rủi ro, Trade-offs & Câu hỏi mở
- Danh sách câu hỏi cần chủ dự án chốt trước Design Gate.
