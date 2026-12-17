# S06 — Thiết kế kiến trúc tổng thể

## 1. Thông tin chung
- **Phase:** S — System Design, Calendar Rules & Database Design (15 task)
- **Mục tiêu Phase:** Thiết kế kiến trúc, thuật toán/nguồn, data model, DB và API/route/cache trước code.
- **Status:** `done` (Reviewer Agent `APPROVED` ở vòng 1/3 — 2026-12-17)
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
- [x] Calendar Engine độc lập với Web.
- [x] kiến trúc đáp ứng FR/NFR, trade-offs và TBD rõ.
- [x] không mặc định thêm Laravel/Redis/DB.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Design:** Chỉ tạo tài liệu/mockup/prototype tách biệt; **KHÔNG** scaffold source code, không tạo DB thật trước khi `G02` được duyệt.

## 6. Nhật ký & Kết quả nghiệm thu
- **Trạng thái:** `done` (2026-12-17)
- **Vòng 1/3 (Reviewer `b0cd8cc6`):** `APPROVED` — xác nhận đạt 3/3 AC, `packages/calendar-engine` Pure TS độc lập 11 module DAG, 3 sơ đồ Mermaid (Context, Container/Component, Deployment Docker-first), mapping FR/NFR đầy đủ, loại bỏ Laravel/Redis/queue, cô lập lưu trữ qua `RuleRepository` port chờ `S08`/`S15`/`G02`, 0 link hỏng.
- **Đầu ra & Bằng chứng:** [docs/01-system-design.md](../docs/01-system-design.md) (339 dòng), [docs/adr/ADR-003-004.md](../docs/adr/ADR-003-004.md) (134 dòng), [docs/project/task-log.md](../docs/project/task-log.md)
