# U03 — Thiết kế App Shell và component shared

## 1. Thông tin chung
- **Phase:** U — UI/UX Design từng màn hình (13 task)
- **Mục tiêu Phase:** Thiết kế riêng từng màn hình, desktop và mobile browser; prototype + component + state matrix.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** U02,S11

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Header desktop, mobile menu, footer, breadcrumbs, DateNavigator, date picker, calendar cells, day hero, info card, result/error; quy tắc aria/focus, trạng thái.
- **Đầu ra (Deliverables):** `docs/design/screens/SCR-00-shell.md; docs/design/components.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Component matrix rõ props/variants/usage, responsive 360–1440px, touch/keyboard, heading hierarchy.
- [ ] không thêm filler.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 5. Yêu cầu Thiết kế UI/UX & Prompt Tạo Ảnh (Dành cho Chủ dự án)
- **Màn hình / Phạm vi:** `SCR-00 — App Shell & Shared Components` (Mục 10.2, 11.4 MASTER_DESIGN)
- **Lưu ý khi thực hiện:** Khi triển khai đến task này, **AI phải thông báo và yêu cầu Chủ dự án tạo/cung cấp hoặc duyệt ảnh design/mockup** trước khi chốt tài liệu hoặc chuyển tiếp.
- **Quy chuẩn màu & font (Proposed):** Nền kem `#F8F5EF`, card trắng `#FFFFFF`, đỏ son `#A52B33`, vàng đồng `#A77C3A`, chữ `#232522`, font `Be Vietnam Pro`, Light Mode, nhãn `"Minh họa"` nếu dùng ngày mẫu.

### Prompt tạo ảnh Desktop (`1440px`)
```text
Desktop web UI header, navigation bar, breadcrumb, DateNavigator component, and footer for 'Lịch Việt' Vietnamese Perpetual Calendar, 1440px wide, warm cream #F8F5EF background, white #FFFFFF cards, cinnabar red #A52B33 active states, menu items: Hôm nay, Lịch tháng, Lịch năm, Đổi ngày, Ngày lễ. Clean modern Vietnamese web design.
```

### Prompt tạo ảnh Mobile Web (`390px`)
```text
Mobile web UI 390px header and slide-over accessible menu drawer for 'Lịch Việt', top bar with logo 'LỊCH VIỆT' and hamburger menu button, touch-friendly links, warm cream #F8F5EF and cinnabar red #A52B33.
```

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
