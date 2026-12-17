# U04 — Thiết kế SCR-01 Trang chủ Hôm nay

## 1. Thông tin chung
- **Phase:** U — UI/UX Design từng màn hình (13 task)
- **Mục tiêu Phase:** Thiết kế riêng từng màn hình, desktop và mobile browser; prototype + component + state matrix.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** U03,S13

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Wireframe + high-fidelity desktop/mobile: hero ngày dương/âm, thứ, nguồn, tháng rút gọn, navigation, lễ; nội dung cập nhật lúc đổi ngày; trạng thái unavailable.
- **Đầu ra (Deliverables):** `docs/design/screens/SCR-01-home.md; docs/design/mockups/SCR-01/`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Ngày âm/dương nổi bật, đúng thứ tự đọc, flow chọn ngày/CTA, 360/390/768/1024/1440 không tràn.
- [ ] mock data ghi rõ minh họa.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 5. Yêu cầu Thiết kế UI/UX & Prompt Tạo Ảnh (Dành cho Chủ dự án)
- **Màn hình / Phạm vi:** `SCR-01 — Trang chủ Hôm nay (/)` (FR-01, AC-01)
- **Lưu ý khi thực hiện:** Khi triển khai đến task này, **AI phải thông báo và yêu cầu Chủ dự án tạo/cung cấp hoặc duyệt ảnh design/mockup** trước khi chốt tài liệu hoặc chuyển tiếp.
- **Quy chuẩn màu & font (Proposed):** Nền kem `#F8F5EF`, card trắng `#FFFFFF`, đỏ son `#A52B33`, vàng đồng `#A77C3A`, chữ `#232522`, font `Be Vietnam Pro`, Light Mode, nhãn `"Minh họa"` nếu dùng ngày mẫu.

### Prompt tạo ảnh Desktop (`1440px`)
```text
Desktop web UI mockup 1440px for 'Lịch Việt' Home Page (Hôm nay), 2-column layout on warm cream #F8F5EF background. Left column: traditional-inspired modern tear-off calendar hero card (#FFFFFF) with large bold Solar Day number, Vietnamese weekday, Lunar date ('Ngày ... Âm lịch — Minh họa'), Can Chi badge, 'Xem chi tiết ngày' red CTA button #A52B33. Right column: compact 7-column Monthly Calendar Grid (T2-CN) with today circle highlight and upcoming Vietnamese holidays list. Clean editorial Vietnamese UI.
```

### Prompt tạo ảnh Mobile Web (`390px`)
```text
Mobile web UI mockup 390px for 'Lịch Việt' Home Page (Hôm nay), single-column responsive layout, warm cream #F8F5EF background, large Solar Day hero card at top with Lunar date clearly visible above the fold, followed by Can Chi/Solar term summary, compact 7-column month grid, and upcoming holidays. High contrast, no horizontal overflow.
```

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
