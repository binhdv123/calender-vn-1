# U07 — Thiết kế SCR-04 Lịch năm

## 1. Thông tin chung
- **Phase:** U — UI/UX Design từng màn hình (13 task)
- **Mục tiêu Phase:** Thiết kế riêng từng màn hình, desktop và mobile browser; prototype + component + state matrix.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** U03,S03,S12

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Wireframe + hifi 12 mini months, năm trước/sau/picker, highlight today/lễ, link tới tháng, responsive 1–4 cột.
- **Đầu ra (Deliverables):** `docs/design/screens/SCR-04-year.md; docs/design/mockups/SCR-04/`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Có đủ 12 tháng.
- [ ] số ngày đọc được.
- [ ] không tạo hàng trăm tab stop thừa, điều hướng rõ.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 5. Yêu cầu Thiết kế UI/UX & Prompt Tạo Ảnh (Dành cho Chủ dự án)
- **Màn hình / Phạm vi:** `SCR-04 — Lịch năm (/lich-nam/YYYY)` (FR-04, AC-04)
- **Lưu ý khi thực hiện:** Khi triển khai đến task này, **AI phải thông báo và yêu cầu Chủ dự án tạo/cung cấp hoặc duyệt ảnh design/mockup** trước khi chốt tài liệu hoặc chuyển tiếp.
- **Quy chuẩn màu & font (Proposed):** Nền kem `#F8F5EF`, card trắng `#FFFFFF`, đỏ son `#A52B33`, vàng đồng `#A77C3A`, chữ `#232522`, font `Be Vietnam Pro`, Light Mode, nhãn `"Minh họa"` nếu dùng ngày mẫu.

### Prompt tạo ảnh Desktop (`1440px`)
```text
Desktop web UI mockup 1440px for 'Lịch Việt' Yearly Overview (Lịch năm), 3-column or 4-column grid of 12 mini-month calendars on warm cream #F8F5EF, year navigator (< Chọn năm > Năm nay) at top, clean solar numbers with today circle and holiday markers, clickable month headers, major holidays summary at bottom.
```

### Prompt tạo ảnh Mobile Web (`390px`)
```text
Mobile web UI mockup 390px for 'Lịch Việt' Yearly Overview, 1-column or spacious 2-column stack of 12 mini-month cards, readable numbers, touch-friendly month links, no horizontal overflow.
```

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
