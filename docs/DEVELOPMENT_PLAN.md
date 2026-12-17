# Development Plan — Lịch Việt

> **Trạng thái:** Draft — Chỉ thực hiện triển khai code sau khi qua Design Gate  
> **Tham chiếu:** [MASTER_DESIGN.md](./MASTER_DESIGN.md) (Mục 16, 17)

## Giai đoạn 0 — Design & Discovery (Hiện tại)
- Hoàn thiện `SYSTEM_DESIGN.md`, `CALENDAR_RULES.md`, `UI_UX_DESIGN.md` và các ADR.
- Chốt các câu hỏi mở (Mục 19) và duyệt Design Gate.

## Giai đoạn 1 — Foundation & Calendar Engine
- Scaffold workspace (`Next.js` + `TypeScript strict` + `pnpm`).
- Triển khai `packages/calendar-engine` và bộ test fixture độc lập.

## Giai đoạn 2 — MVP Web
- Triển khai lần lượt các vertical slices: Layout & Design System → Home/Day → Month/Year → Converter → Holiday/Methodology → SEO/Cache/Error.

## Giai đoạn 3 — Production Readiness
- Staging, QA, Accessibility/SEO audit, Performance baseline, Monitoring & Rollback.
