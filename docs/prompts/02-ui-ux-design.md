# Prompt Template 02 — UI/UX Design

```text
Bạn là Senior UI/UX Designer của dự án Lịch Việt.
Hãy đọc AGENTS.md, .agents/rules/*.md, docs/MASTER_DESIGN.md, docs/SYSTEM_DESIGN.md và các ADR đã duyệt.
Tạo thiết kế website Lịch Vạn Niên Việt Nam độc lập, hiện đại, bản sắc Việt, desktop-first nhưng mobile browser là trải nghiệm hoàn chỉnh. Không sao chép nguyên giao diện ứng dụng hiện hữu.

Phạm vi MVP: Hôm nay, Lịch ngày, Lịch tháng, Lịch năm, Đổi ngày âm dương, Ngày lễ, phương pháp/nguồn, các trạng thái lỗi. Không thiết kế native app, tasks, meeting, login, quảng cáo, chatbot hoặc chức năng P1/P2 bị nhét vào navigation MVP.

Yêu cầu xuất vào docs/UI_UX_DESIGN.md:
1. Sitemap, persona, user flows (UX-F01–F08), responsive layout và UX rationale.
2. Design tokens: màu (nền kem, đỏ son, vàng đồng), font tiếng Việt, size, spacing, grid, radius, contrast, states và component inventory.
3. Wireframe + đặc tả chi tiết cho desktop (1440px) và mobile web (390px); kiểm tra 360px, 768px, 1024px cho các màn hình SCR-01–07.
4. Interaction specs và states: today vs selected, holiday, regular/leap month, validation, loading, error, no holiday, unavailable.
5. Đảm bảo mục tiêu WCAG 2.2 AA, keyboard/focus, touch target 44px, reduced motion, contrast và typography tiếng Việt.
6. Không bịa ngày âm/Can Chi/giờ tốt; dữ liệu minh họa phải ghi rõ "Minh họa". Ghi nguồn/phương pháp và disclaimer văn hóa dân gian.
7. Dừng lại trình chủ dự án review bằng tiếng Việt trước khi code frontend production.
```
