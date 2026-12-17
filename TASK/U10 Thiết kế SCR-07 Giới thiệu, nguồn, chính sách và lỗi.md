# U10 — Thiết kế SCR-07 Giới thiệu, nguồn, chính sách và lỗi

## 1. Thông tin chung
- **Phase:** U — UI/UX Design từng màn hình (13 task)
- **Mục tiêu Phase:** Thiết kế riêng từng màn hình, desktop và mobile browser; prototype + component + state matrix.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** U03,S12,S14

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Thiết kế page phương pháp/nguồn, chính sách, 404, invalid date/out-of-range, server error/retry; phiên bản rule, kênh feedback nếu đã chốt.
- **Đầu ra (Deliverables):** `docs/design/screens/SCR-07-support.md; docs/design/mockups/SCR-07/`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Các lỗi có hướng hồi phục.
- [ ] không lộ stack.
- [ ] trang nguồn ghi phạm vi hỗ trợ/giới hạn.
- [ ] không logo/text giả.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 5. Yêu cầu Thiết kế UI/UX & Prompt Tạo Ảnh (Dành cho Chủ dự án)
- **Màn hình / Phạm vi:** `SCR-07 — Giới thiệu, Phương pháp, Chính sách & Trang lỗi` (AC-02, NFR-10, Mục 12 SCR-07)
- **Lưu ý khi thực hiện:** Khi triển khai đến task này, **AI phải thông báo và yêu cầu Chủ dự án tạo/cung cấp hoặc duyệt ảnh design/mockup** trước khi chốt tài liệu hoặc chuyển tiếp.
- **Quy chuẩn màu & font (Proposed):** Nền kem `#F8F5EF`, card trắng `#FFFFFF`, đỏ son `#A52B33`, vàng đồng `#A77C3A`, chữ `#232522`, font `Be Vietnam Pro`, Light Mode, nhãn `"Minh họa"` nếu dùng ngày mẫu.

### Prompt tạo ảnh Desktop (`1440px`)
```text
Desktop web UI mockup 1440px for 'Lịch Việt' Methodology & 404/Out-of-Range Error Pages, warm cream #F8F5EF, readable 65-75ch article layout for Methodology/Sources, and friendly Error/404 card with clear recovery buttons ('Về Hôm nay', 'Xem Lịch tháng', 'Đổi ngày').
```

### Prompt tạo ảnh Mobile Web (`390px`)
```text
Mobile web UI mockup 390px for 'Lịch Việt' Methodology and friendly 404/Out-of-Range Error state with clear Vietnamese guidance and recovery CTA buttons.
```

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
