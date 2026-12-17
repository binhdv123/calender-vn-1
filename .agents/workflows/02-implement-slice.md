# Workflow 02: Triển khai Từng Chức năng (Vertical Slice)

**Mục tiêu:** Triển khai từng tính năng MVP (`FR-01` đến `FR-07`) an toàn, có kiểm soát và có test đầy đủ.

1. **Chọn 1 task từ `docs/TASKS.md`** (ví dụ `DEV-02` hoặc `DEV-06`).
2. **Kích hoạt skill `lich-viet-feature-slice`:**
   - Đọc FR/AC liên quan trong `docs/MASTER_DESIGN.md`.
   - Lập implementation plan (nêu rõ thay đổi ở `packages/calendar-engine` và `apps/web`, danh sách test cases).
   - **Dừng chờ chủ dự án duyệt plan.**
3. **Triển khai theo thứ tự:**
   - Domain & Engine (`packages/calendar-engine`) + unit/fixture tests.
   - Web route, feature & UI (`apps/web`) + component/E2E tests.
4. **Kiểm tra & Nghiệm thu:**
   - Chạy `typecheck`, `lint`, `test`, `build`.
   - Cập nhật trạng thái trong `docs/TASKS.md`.
   - Báo cáo kết quả thực tế bằng tiếng Việt.
