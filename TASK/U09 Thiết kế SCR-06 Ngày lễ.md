# U09 — Thiết kế SCR-06 Ngày lễ

## 1. Thông tin chung
- **Phase:** U — UI/UX Design từng màn hình (13 task)
- **Mục tiêu Phase:** Thiết kế riêng từng màn hình, desktop và mobile browser; prototype + component + state matrix.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** U03,S05,S12

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Wireframe + hifi năm, filter, nhóm tháng, card/list ngày, loại lễ, link chi tiết, empty, nguồn/ghi chú lịch nghỉ.
- **Đầu ra (Deliverables):** `docs/design/screens/SCR-06-holidays.md; docs/design/mockups/SCR-06/`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Phân biệt lễ/kỷ niệm/truyền thống.
- [ ] không khẳng định lịch nghỉ thiếu nguồn.
- [ ] bộ lọc và mobile layout rõ.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 5. Yêu cầu Thiết kế UI/UX & Prompt Tạo Ảnh (Dành cho Chủ dự án)
- **Màn hình / Phạm vi:** `SCR-06 — Ngày lễ & Sự kiện (/ngay-le/YYYY)` (FR-06, AC-06)
- **Lưu ý khi thực hiện:** Khi triển khai đến task này, **AI phải thông báo và yêu cầu Chủ dự án tạo/cung cấp hoặc duyệt ảnh design/mockup** trước khi chốt tài liệu hoặc chuyển tiếp.
- **Quy chuẩn màu & font (Proposed):** Nền kem `#F8F5EF`, card trắng `#FFFFFF`, đỏ son `#A52B33`, vàng đồng `#A77C3A`, chữ `#232522`, font `Be Vietnam Pro`, Light Mode, nhãn `"Minh họa"` nếu dùng ngày mẫu.

### Prompt tạo ảnh Desktop (`1440px`)
```text
Desktop web UI mockup 1440px for 'Lịch Việt' Vietnamese Holidays Page (Ngày lễ và sự kiện), year selector, category filter pills (Tất cả | Ngày lễ | Kỷ niệm | Truyền thống), chronological timeline grouped by month showing Solar/Lunar dates and category badges, clear note distinguishing commemoration days from official public holidays.
```

### Prompt tạo ảnh Mobile Web (`390px`)
```text
Mobile web UI mockup 390px for 'Lịch Việt' Holidays Page, scrollable filter pills, clean vertical list of holiday cards grouped by month, clickable rows linking to day details.
```

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
