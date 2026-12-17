# S06 — Thiết kế kiến trúc tổng thể

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `inprogress` (`IN_PROGRESS`)
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** A03,S02,S03

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** So sánh Next.js-only, backend riêng, SSG/SSR; vẽ context, component, module boundaries, dependencies, deployment context; chốt tech stack đề xuất.
- **Đầu ra (Deliverables):** `docs/01-system-design.md; docs/adr/ADR-003-004.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Calendar Engine độc lập với Web.
- [ ] kiến trúc đáp ứng FR/NFR, trade-offs và TBD rõ.
- [ ] không mặc định thêm Laravel/Redis/DB.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
