# U05 — Thiết kế SCR-02 Lịch ngày

## 1. Thông tin chung
- **Phase:** U — UI/UX Design từng màn hình (13 task)
- **Mục tiêu Phase:** Thiết kế riêng từng màn hình, desktop và mobile browser; prototype + component + state matrix.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** U03,S03,S04

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Wireframe + hifi: hero, ngày trước/sau, date picker, copy link, Can Chi/tiết khí/giờ tốt, lễ, disclaimer, nút biên range, unavailable/empty.
- **Đầu ra (Deliverables):** `docs/design/screens/SCR-02-day.md; docs/design/mockups/SCR-02/`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Mỗi dữ liệu hiển thị có nguồn contract.
- [ ] thông tin dân gian tách rõ.
- [ ] CTA/keyboard/focus/disabled đúng, desktop/mobile được duyệt.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 5. Yêu cầu Thiết kế UI/UX & Prompt Tạo Ảnh (Dành cho Chủ dự án)
- **Màn hình / Phạm vi:** `SCR-02 — Lịch ngày (/lich-ngay/YYYY-MM-DD)` (FR-02, AC-02, FR-07 (P0*))
- **Lưu ý khi thực hiện:** Khi triển khai đến task này, **AI phải thông báo và yêu cầu Chủ dự án tạo/cung cấp hoặc duyệt ảnh design/mockup** trước khi chốt tài liệu hoặc chuyển tiếp.
- **Quy chuẩn màu & font (Proposed):** Nền kem `#F8F5EF`, card trắng `#FFFFFF`, đỏ son `#A52B33`, vàng đồng `#A77C3A`, chữ `#232522`, font `Be Vietnam Pro`, Light Mode, nhãn `"Minh họa"` nếu dùng ngày mẫu.

### Prompt tạo ảnh Desktop (`1440px`)
```text
Desktop web UI mockup 1440px for 'Lịch Việt' Day Detail Page (Lịch ngày), warm cream #F8F5EF background. Top DateNavigator (Ngày trước / Chọn ngày / Hôm nay / Ngày sau). 2-column main area: large Solar/Lunar hero card with copy-link button & holiday badge on left; Calendar Info card (Can Chi năm/tháng/ngày, Tiết khí, source note) on right. Below: 12-hour Auspicious/Inauspicious Hours table (Giờ Hoàng Đạo tham khảo) with clear text labels and cultural disclaimer banner.
```

### Prompt tạo ảnh Mobile Web (`390px`)
```text
Mobile web UI mockup 390px for 'Lịch Việt' Day Detail Page, vertical stack: DateNavigator, Solar/Lunar hero card, core Can Chi & Tiết khí card, 12-hour table with clear text labels (no color-only indicators), and cultural reference disclaimer.
```

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
