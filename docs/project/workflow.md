# Quy trình Làm việc & Quản lý Dự án bằng AI — Lịch Việt

- **Task ID:** A02
- **Tham chiếu:** [AGENTS.md](../../AGENTS.md) · [MASTER_DESIGN.md](../MASTER_DESIGN.md) · [PLAN TASK.md](../PLAN%20TASK.md) · [00-product-brief.md](../00-product-brief.md)

---

## 1. Nguyên tắc Cốt lõi cho AI Agent (Antigravity)

1. **Làm đúng 1 task tại một thời điểm:** Chỉ thực hiện Task ID được giao, không tự ý mở rộng scope hay làm gộp task khác.
2. **Đọc tài liệu trước khi hành động:** Luôn đọc `AGENTS.md`, `.agents/rules/*.md`, `docs/MASTER_DESIGN.md`, `docs/00-product-brief.md`, `docs/project/task-log.md` và file task tương ứng trong `TASK/`.
3. **Không code trước Design Gate (`G02`):** Trong các Phase `A`, `S`, `U`, `G`, chỉ tạo tài liệu, sơ đồ, ADR, wireframe/prototype tách biệt; **cấm** scaffold source code, tạo DB thật hoặc deploy.
4. **Cấm bịa dữ liệu lịch:** Không tự suy đoán ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay lịch nghỉ lễ. Không dùng `month = 13` cho tháng nhuận (phải dùng `isLeapMonth: boolean`). Dữ liệu văn hóa thiếu nguồn phải trả trạng thái `unavailable`.
5. **Cấm đánh dấu `done` khi thiếu bằng chứng:** Mọi kết luận hoàn thành phải kèm đường dẫn file thay đổi, kết quả kiểm tra/test chạy thật hoặc đối chiếu tài liệu. Không hạ thấp expected để che lỗi.
6. **Giao tiếp bằng tiếng Việt:** Mọi kế hoạch, câu hỏi, báo cáo và tài liệu nghiệp vụ phải viết bằng tiếng Việt rõ ràng.

---

## 2. Quy trình Thực hiện Một Task (7 Bước)

```text
1. Kiểm tra DoR (Dependencies đã done?)
   ↓
2. Đọc yêu cầu, AC & tài liệu liên quan
   ↓
3. Lập Implementation Plan (phạm vi, file dự kiến, test/verify, rủi ro)
   ↓
4. DỪNG CHỜ CHỦ DỰ ÁN DUYỆT PLAN
   ↓
5. Thực hiện đúng phạm vi (nếu gặp task UI/UX cần ảnh mockup → DỪNG HỎI CHỦ DỰ ÁN)
   ↓
6. Kiểm tra thật & ghi nhận bằng chứng (test/lint/typecheck/build hoặc review checklist)
   ↓
7. Báo cáo theo mẫu, cập nhật docs/project/task-log.md & chờ Chủ dự án nghiệm thu → done
```

### Quy định riêng cho Task UI/UX & Asset (Phase U & Phase W)
- Khi bắt đầu các task `U02`–`U13` hoặc `W01`, `W06`–`W13`, AI **bắt buộc kiểm tra** mục *Yêu cầu Thiết kế UI/UX & Prompt Tạo Ảnh* trong file `TASK/<ID> ...md`.
- Nếu chưa có ảnh mockup/design được Chủ dự án cung cấp hoặc duyệt, AI **phải dừng lại, gửi prompt tạo ảnh và yêu cầu Chủ dự án xác nhận** trước khi chốt spec hoặc viết UI code.

---

## 3. Quy ước Task ID, Trạng thái & Thư mục `TASK/`

### 3.1 Cấu trúc Task ID
- Định dạng chuẩn: `<PHASE><2 chữ số>` (ví dụ: `A01`, `S06`, `U04`, `G02`, `F01`, `C04`, `W06`, `Q01`, `R01`, `X01`).
- Nếu task quá lớn (`Size: L`), tách subtask dạng `<ID>.1`, `<ID>.2` (ví dụ: `C04.1`, `C04.2`); task mẹ chỉ `done` khi toàn bộ subtask `done`.

### 3.2 Trạng thái trong `TASK/` và `docs/PLAN TASK.md`
| Trạng thái trong `TASK/` | Trạng thái trong `PLAN TASK.md` | Ý nghĩa & Quy tắc |
|---|---|---|
| `open` | `TODO` | Chưa thực hiện; file tên `<ID> <Tiêu đề>.md`. |
| `inprogress` | `IN_PROGRESS` / `IN_REVIEW` | Đang làm hoặc đã xong phần AI và đang chờ Chủ dự án duyệt/nghiệm thu; file tên `<ID> <Tiêu đề>.md`. |
| `done` | `DONE` | Đã đạt đủ AC, có bằng chứng thực tế và được Chủ dự án nghiệm thu; **đổi tên file thành `<ID> <Tiêu đề> (done).md`**. |
| `blocked` | `BLOCKED` | Thiếu nguồn dữ liệu, thiếu dependency hoặc chờ quyết định kiến trúc/chi phí. |

### 3.3 Các Gate Bắt buộc Chủ Dự Án Phê Duyệt
`A04` (Scope & Open Questions) → `S08` (Storage/DB) → `S15` (System Design) → `U13` (UI/UX & Prototype) → **`G02` (Design Gate — mở khóa code)** → `C12`/`Q01` (Engine & Fixtures) → `Q09` (QA MVP) → `R03` (UAT Staging) → `R05` (Production Release).

---

## 4. Quy ước Nhánh Git & Commit

- **Nhánh chính:** `main` (luôn sạch, chạy được).
- **Quy ước đặt tên nhánh theo Task ID:**
  - Tài liệu / Thiết kế: `docs/<TASK_ID>-<mo-ta-ngan>` (ví dụ: `docs/S01-lunar-sources`, `docs/U04-home-ui`)
  - Tính năng / Code mới: `feat/<TASK_ID>-<mo-ta-ngan>` (ví dụ: `feat/F01-docker-workspace`, `feat/C04-solar-to-lunar`)
  - Sửa lỗi: `fix/<TASK_ID>-<mo-ta-ngan>` hoặc `fix/BUG-<xxx>-<mo-ta-ngan>`
  - Hạ tầng / Tooling / CI: `chore/<TASK_ID>-<mo-ta-ngan>`
- **Quy ước Commit Message:** `<type>(<TASK_ID>): <mô tả ngắn gọn>` (ví dụ: `docs(A02): add project workflow and AI guidelines`).
- **Quy tắc an toàn Git:** Không commit `.env`, API key, mật khẩu; không `push --force` lên `main`; chỉ `push`/deploy khi đúng quy trình và được phép.

---

## 5. Bảo mật & Môi trường Phát triển (Docker-first)

- **Bảo mật:** Chỉ lưu `.env.example` (tên biến mẫu) trong Git. Không log PII, không lộ stack trace ra production, validate mọi input/route ngày tháng trên server.
- **Môi trường (từ `F01` trở đi):** Phát triển theo chuẩn **Docker-first Development** (`make up` / `docker compose up -d`), chạy Next.js + Prisma + MySQL + Vitest + Playwright trong container để đồng nhất giữa mọi máy.

---

## 6. Mẫu Báo cáo Hoàn thành Task

Mỗi lần hoàn thành task và chuyển sang chờ review (`inprogress` / `IN_REVIEW`), AI báo cáo bằng tiếng Việt gồm đủ các mục:
1. **Files đã tạo / chỉnh sửa** (kèm link).
2. **AC Checklist** (từng tiêu chí đạt / chưa đạt).
3. **Bằng chứng kiểm tra thực tế** (lệnh đã chạy, output thật hoặc phương pháp đối chiếu tài liệu; ghi rõ phần chưa kiểm chứng nếu có).
4. **Rủi ro, giả định & quyết định cần duyệt**.
5. **Đề xuất Task ID tiếp theo.**
