# F01 — Khởi tạo repository và workspace

## 1. Thông tin chung
- **Phase:** F — Foundation / Project Setup (4 task)
- **Mục tiêu Phase:** Khởi tạo project, tooling, test, CI và source manifest.
- **Status:** `open`
- **Priority:** `P0` | **Size:** `M`
- **Depends on:** G02

## 2. Yêu cầu & Phạm vi công việc
- **Công việc chi tiết:** Thiết lập **Docker-first Development** (không cần cài Node.js, MySQL hay pnpm trực tiếp trên máy host — chỉ cần Docker & Docker Compose). Tạo `Dockerfile`, `docker-compose.yml` (container `app`: Next.js + Node.js + TS + pnpm + Prisma ở port `3000`; container `mysql`: MySQL port nội bộ `3306` + Docker Volume bền vững) và `Makefile` (`make up`, `make down`, `make migrate`, `make test`, `make build`). Khởi tạo pnpm workspace (`apps/web/`, `packages/calendar-engine/`), TypeScript strict, aliases, `.gitignore`, `.env.example`.
- **Đầu ra (Deliverables):** `Dockerfile; docker-compose.yml; Makefile; package.json; pnpm-workspace.yaml; pnpm-lock.yaml; apps/web/; packages/calendar-engine/; .env.example; README.md`
- **Tài liệu tham chiếu bắt buộc:**
  - [AGENTS.md](../AGENTS.md) & [.agents/rules/](../.agents/rules/)
  - [docs/MASTER_DESIGN.md](../docs/MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [docs/00-product-brief.md](../docs/00-product-brief.md) (Phạm vi MVP đã chốt)

## 3. Acceptance Criteria (Tiêu chí nghiệm thu)
- [ ] Chỉ cần chạy `make up` hoặc `docker compose up -d` là khởi động được `app` (port `3000`) và `mysql` (port nội bộ `3306` + volume) mà không cần cài Node.js/MySQL/pnpm trên máy host.
- [ ] Toàn bộ thao tác dev, migration, build và test đều chạy được bên trong container; repo sạch.
- [ ] versions/commands documented.
- [ ] không commit secret (chỉ có `.env.example`).

## 4. Ràng buộc & Quy trình thực hiện
- **Trước khi làm (DoR):** Kiểm tra các task phụ thuộc đã `done`; lập kế hoạch thực hiện chi tiết và **dừng chờ Chủ dự án duyệt plan**.
- **Quy tắc dữ liệu:** Tuyệt đối không bịa ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay ngày nghỉ lễ; không dùng `month = 13` cho tháng nhuận.
- **Ràng buộc Giai đoạn Dev/QA:** Chỉ thực hiện khi `G02` (Design Gate) đã `done`; chạy kiểm tra thật (`typecheck`, `lint`, `test`, `build`) và đính kèm bằng chứng trước khi chuyển `done`.

## 6. Nhật ký & Kết quả nghiệm thu
- *Chưa thực hiện (`open`).*
