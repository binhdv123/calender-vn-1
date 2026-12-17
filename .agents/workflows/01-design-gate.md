# Workflow 01: Qua Design Gate (Giai đoạn 0)

**Mục tiêu:** Hoàn thiện thiết kế kiến trúc, quy ước lịch và UI/UX trước khi scaffold repo hay viết code production.

1. **Chốt phạm vi & câu hỏi mở (`DESIGN-01`):**
   - Rà soát 10 câu hỏi tại Mục 19 của `docs/MASTER_DESIGN.md`.
   - Ghi nhận các giả định (assumptions) nếu chủ dự án chưa chốt ngay.
2. **System Design & Calendar Rules (`DESIGN-02`, `DESIGN-03`):**
   - Sử dụng skill `lich-viet-design-review`.
   - Hoàn thiện `docs/SYSTEM_DESIGN.md` và `docs/CALENDAR_RULES.md`.
   - Lập các ADR bắt buộc trong `docs/adr/` (đặc biệt thuật toán/thư viện âm lịch, múi giờ, phạm vi năm, quy ước FR-07, nguồn ngày lễ).
3. **UI/UX Design (`DESIGN-04`, `DESIGN-05`):**
   - Hoàn thiện `docs/UI_UX_DESIGN.md` cho `SCR-01` đến `SCR-07` (desktop `1440px`, mobile `390px`, tablet `768px`).
   - Kiểm tra state matrix (today vs selected, holiday, leap month, unavailable, error).
4. **Cổng phê duyệt (Design Gate):**
   - Đối chiếu checklist Mục 23 của `docs/MASTER_DESIGN.md`.
   - Chờ chủ dự án duyệt trước khi chuyển sang Workflow 02.
