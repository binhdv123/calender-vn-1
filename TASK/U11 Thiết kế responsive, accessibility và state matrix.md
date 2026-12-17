# U11 — Thiết kế responsive, accessibility và state matrix

## 1. Thông tin chung
- **Phase:** U — UI/UX Design từng màn hình (13 task)
- **Mục tiêu Phase:** Thiết kế riêng từng màn hình, desktop và mobile browser; prototype + component + state matrix.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** U04,U05,U06,U07,U08,U09,U10

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Review toàn bộ mockup ở 360, 390, 768, 1024, 1440 px; 200% zoom, contrast, keyboard, focus, touch, reduced motion; loading, error, unavailable, empty, selected/today.
- **Đầu ra (Deliverables):** `docs/design/responsive-a11y.md; docs/design/state-matrix.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Có annotated mockup/evidence theo viewport, không overflow/overlap.
- [ ] trạng thái phức tạp và error có thể hiểu được.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 5. Yêu cầu Thiết kế UI/UX & Prompt Tạo Ảnh (Dành cho Chủ dự án)
- **Màn hình / Phạm vi:** `Responsive, Accessibility & State Matrix (Toàn hệ thống)` (NFR-06, NFR-07, Mục 13)
- **Lưu ý khi thực hiện:** Khi triển khai đến task này, **AI phải thông báo và yêu cầu Chủ dự án tạo/cung cấp hoặc duyệt ảnh design/mockup** trước khi chốt tài liệu hoặc chuyển tiếp.
- **Quy chuẩn màu & font (Proposed):** Nền kem `#F8F5EF`, card trắng `#FFFFFF`, đỏ son `#A52B33`, vàng đồng `#A77C3A`, chữ `#232522`, font `Be Vietnam Pro`, Light Mode, nhãn `"Minh họa"` nếu dùng ngày mẫu.

### Prompt tạo ảnh Desktop (`1440px`)
```text
UI state matrix sheet for 'Lịch Việt': showing Loading Skeleton, Empty Holiday State, Unavailable Cultural Data State, Form Validation Error, Out-of-Range Disabled State, Copy Success Toast, and Focus Ring (#1268B3) accessibility indicators.
```

### Prompt tạo ảnh Mobile Web (`390px`)
```text
Responsive breakpoint comparison sheet for 'Lịch Việt' at 360px, 390px, 768px, 1024px, and 1440px showing zero horizontal overflow and readable Vietnamese text.
```

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
