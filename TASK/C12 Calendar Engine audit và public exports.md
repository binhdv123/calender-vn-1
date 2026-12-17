# C12 — Calendar Engine audit và public exports

## 1. Thông tin chung
- **Phase:** C — Calendar Engine (12 task)
- **Mục tiêu Phase:** Phát triển và xác minh lõi lịch dương/âm, dữ liệu văn hóa và aggregate.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** C03,C04,C05,C06,C10,C11

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Test fixtures toàn phạm vi được hỗ trợ nếu phù hợp, property, strict types, performance baseline, license và boundary imports; fix lỗi có regression.
- **Đầu ra (Deliverables):** `packages/calendar-engine/src/index.ts; coverage report; docs/reviews/engine-review.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Independent fixtures pass, range được công bố.
- [ ] coverage target theo Master Design hoặc waiver được duyệt.
- [ ] review source version/FR-07.

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Dev/QA:** Chỉ thực hiện khi `G02` (Design Gate) đã `done`; chạy kiểm tra thật (`typecheck`, `lint`, `test`, `build`) và đính kèm bằng chứng trước khi chuyển `done`.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
