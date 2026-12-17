# U08 — Thiết kế SCR-05 Đổi ngày âm dương

## 1. Thông tin chung
- **Phase:** U — UI/UX Design từng màn hình (13 task)
- **Mục tiêu Phase:** Thiết kế riêng từng màn hình, desktop và mobile browser; prototype + component + state matrix.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** U03,S03,S11

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Wireframe + hifi hai tab/chiều, date inputs, tháng thường/nhuận, validation invalid/range, result/edit/reset/copy, link lịch ngày.
- **Đầu ra (Deliverables):** `docs/design/screens/SCR-05-converter.md; docs/design/mockups/SCR-05/`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Không mơ hồ tháng nhuận.
- [ ] error gắn field.
- [ ] result cũ không gây hiểu nhầm.
- [ ] bàn phím/touch sử dụng được.
- [ ] form desktop/mobile approved.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 5. Yêu cầu Thiết kế UI/UX & Prompt Tạo Ảnh (Dành cho Chủ dự án)
- **Màn hình / Phạm vi:** `SCR-05 — Đổi ngày âm dương (/doi-ngay-am-duong)` (FR-05, AC-05)
- **Lưu ý khi thực hiện:** Khi triển khai đến task này, **AI phải thông báo và yêu cầu Chủ dự án tạo/cung cấp hoặc duyệt ảnh design/mockup** trước khi chốt tài liệu hoặc chuyển tiếp.
- **Quy chuẩn màu & font (Proposed):** Nền kem `#F8F5EF`, card trắng `#FFFFFF`, đỏ son `#A52B33`, vàng đồng `#A77C3A`, chữ `#232522`, font `Be Vietnam Pro`, Light Mode, nhãn `"Minh họa"` nếu dùng ngày mẫu.

### Prompt tạo ảnh Desktop (`1440px`)
```text
Desktop web UI mockup 1440px for 'Lịch Việt' Lunar-Solar Date Converter (Đổi ngày âm dương), centered clean card on warm cream #F8F5EF, 2-mode toggle ('Dương → Âm' | 'Âm → Dương'), labeled Ngày/Tháng/Năm inputs, explicit 'Tháng thường / Tháng nhuận' selector, red #A52B33 'Đổi ngày' button, clear Result card below with 'Xem lịch ngày' & 'Sao chép' actions.
```

### Prompt tạo ảnh Mobile Web (`390px`)
```text
Mobile web UI mockup 390px for 'Lịch Việt' Lunar-Solar Date Converter, full-width stacked form inputs with 44px height, clear inline validation error state example, and clean result card below.
```

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
