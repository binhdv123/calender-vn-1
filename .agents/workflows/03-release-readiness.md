# Workflow 03: Kiểm tra Sẵn sàng Phát hành (Release Readiness)

**Mục tiêu:** Đảm bảo chất lượng trước khi deploy staging/production (Giai đoạn 3).

1. **Kích hoạt skill `lich-viet-qa-review`.**
2. **Chạy toàn bộ Quality Gates (Mục 15.3 `docs/MASTER_DESIGN.md`):**
   - Lint, format, TypeScript strict typecheck.
   - Unit + property + independent fixture tests (100% pass, không skip).
   - Production build (không lỗi hydration, kiểm tra rollover nửa đêm `Asia/Ho_Chi_Minh`).
   - E2E trên desktop (`1440px`), tablet (`768px`), mobile (`360px`, `390px`).
   - Kiểm tra SEO (canonical, sitemap, robots, 404, SSR HTML không JS) và Accessibility (WCAG 2.2 AA).
3. **Cập nhật tài liệu & Release Notes:**
   - Ghi nhận rule version, engine version, changelog và quy trình rollback.
   - Trình chủ dự án phê duyệt phát hành.
