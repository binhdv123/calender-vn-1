# Quy trình Multi-Agent Development & Quản lý Dự án — Lịch Việt

- **Task ID:** A02
- **Tham chiếu:** [AGENTS.md](../../AGENTS.md) · [MASTER_DESIGN.md](../MASTER_DESIGN.md) · [PLAN TASK.md](../PLAN%20TASK.md) · [00-product-brief.md](../00-product-brief.md)

---

## 1. Kiến trúc Multi-Agent (Context Độc Lập)

Dự án áp dụng mô hình **Multi-Agent Development với AI Review tự động**, tách biệt 3 vai trò có context độc lập:

| Vai trò | Agent / Spec | Trách nhiệm | Giới hạn quyền hạn |
|---|---|---|---|
| **Coordinator** | Agent chính (điều phối) | Kiểm tra DoR/dependency, giao 1 Task ID, kích hoạt vòng Dev ↔ Review, cập nhật `TASK/` & `task-log.md` sau `APPROVED`, chuyển task kế tiếp trong Phase được phép. | Không tự bỏ qua Reviewer; không vượt Gate cần Chủ dự án duyệt. |
| **Developer Agent** | [.agents/agents/developer.md](../../.agents/agents/developer.md) | Phân tích yêu cầu, lập plan, thực thi đúng 1 Task ID, chạy kiểm tra, lập report + cung cấp evidence (`IN_REVIEW`), sửa lỗi khi có `REQUEST_CHANGES`. | **Không** tự duyệt `APPROVED`, **không** tự đánh dấu `DONE`, không đổi scope/AC. |
| **Reviewer Agent** | [.agents/agents/reviewer.md](../../.agents/agents/reviewer.md) | Kiểm định độc lập: đọc trực tiếp file, kiểm tra `git diff`, đối chiếu `MASTER_DESIGN.md`, `PLAN TASK.md`, AC và tự chạy kiểm thử độc lập (nếu phù hợp); ra quyết định `APPROVED` / `REQUEST_CHANGES` / `BLOCKED`. | **Không** tự sửa code/tài liệu thay Developer; không tin mặc định vào report của Developer. |

### Khả năng Antigravity hỗ trợ
1. **Custom Subagents (`define_subagent` + `invoke_subagent` + `send_message`):** Khởi tạo `Developer` và `Reviewer` trong từng phiên theo spec `.agents/agents/*.md`, mỗi agent giữ `conversationId` và context riêng biệt.
2. **Dynamic Workflows (`run_workflow`):** Chạy script Python tái sử dụng [.agents/workflows/scripts/task_review_loop.py](../../.agents/workflows/scripts/task_review_loop.py) (xem [04-multi-agent-review-loop.md](../../.agents/workflows/04-multi-agent-review-loop.md)) để tự động hóa vòng lặp `Developer ↔ Reviewer` tối đa 3 vòng và trả kết quả JSON có cấu trúc.

---

## 2. Máy trạng thái & Vòng lặp Review (Tối đa 3 vòng)

```text
TODO (open)
  ↓  Coordinator kiểm tra dependency DONE & phạm vi Phase được phép
IN_PROGRESS (inprogress)
  ↓  Developer thực hiện task, cung cấp report + evidence
IN_REVIEW (inprogress)
  ↓  Reviewer kiểm tra độc lập (file, git diff, docs gốc, AC, test độc lập)
  ├── APPROVED ──→ Coordinator cập nhật DONE (<ID> <Tiêu đề> (done).md),
  │                PLAN TASK.md & task-log.md
  │                ├── Nếu là cuối Phase → Tạo Báo cáo Tổng hợp Phase (`docs/reviews/phase-<X>-summary.md`)
  │                ├── Nếu là Gate bắt buộc / cần ảnh UI / quyết định Chủ dự án → DỪNG CHỜ DUYỆT
  │                └── Nếu đủ điều kiện & trong Phase được phép → Tự động chuyển task kế tiếp
  ├── REQUEST_CHANGES (vòng 1–2) ──→ Developer sửa lỗi ──→ IN_REVIEW
  └── REQUEST_CHANGES (vòng 3 vẫn lỗi) hoặc BLOCKED ──→ Dừng & báo Chủ dự án
```

### Quy tắc Tự động Chuyển Task & Báo cáo Cuối Phase
- **Tự động chuyển task:** Trong phạm vi Phase đang được phép, khi task hiện tại đạt `APPROVED` → `DONE` và **không** phải Gate bắt buộc (cũng không thiếu ảnh UI/mockup hay chạm thay đổi scope/kiến trúc/chi phí), Coordinator tự động chọn task kế tiếp có toàn bộ dependency đã `DONE` để giao cho Developer Agent.
- **Chủ dự án chỉ duyệt tại các mốc quan trọng:** `A04` (Exit Phase A), `S08` (DB), `S15` (System Design), `U02`–`U13` (UI Concept, ảnh mockup & Prototype), **`G02` (Design Gate — mở khóa code)**, `C12`/`Q01` (Engine & Fixtures), `Q09` (QA MVP), `R03` (Staging UAT), `R05` (Production Release).
- **Báo cáo Tổng hợp Cuối Phase:** Khi task cuối cùng của một Phase hoàn thành (`A04`, `S15`, `U13`, `G02`, `F04`, `C12`, `W15`, `Q09`, `R06`), AI tạo file `docs/reviews/phase-<X>-summary.md` tổng hợp toàn bộ task đã `DONE`, deliverables, bằng chứng kiểm thử, rủi ro/vấn đề mở và đề xuất duyệt Gate.

### Nguyên tắc Bất biến
- **Tuân thủ tài liệu & stack:** Mọi task phải tuân thủ `docs/MASTER_DESIGN.md` (v1.2), `docs/PLAN TASK.md`, **Docker-first Development**, **Next.js Full-stack + TypeScript strict + MySQL (Prisma)**.
- **Không gian lận kỹ thuật:** Không thay đổi scope, không bịa dữ liệu lịch (`month = 13`, Can Chi/giờ tốt không nguồn), không bỏ test, không sửa AC để hợp thức hóa lỗi.
- **Không code trước `G02`:** Trước khi Design Gate `G02` được Chủ dự án duyệt, cấm viết production code, cấm scaffold app hoặc tạo DB thật.
- **Quy tắc UI/UX & Asset:** Ở các task `U02`–`U13` và `W01`, `W06`–`W13`, nếu chưa có ảnh mockup/design được Chủ dự án cung cấp hoặc duyệt, dừng ngay (`BLOCKED`) và gửi prompt tạo ảnh để Chủ dự án thực hiện/xác nhận.

---

## 3. Các Quyết định & Gate Bắt buộc Chủ Dự Án Phê Duyệt

AI tự động không được tự phê duyệt các hạng mục sau:
1. Thay đổi **phạm vi MVP**, **kiến trúc** hoặc **UI Design System** (`U02`, `U13`).
2. Các Gate trong `PLAN TASK.md`: `A04`, `S08` (DB), `S15` (System Design), `U13` (UI/UX), **`G02` (Design Gate — mở khóa code)**, `Q09` (QA MVP), `R03` (Staging UAT), `R05` (Production Release).
3. Thao tác **phá hủy dữ liệu**, **push/deploy production**, hoặc **phát sinh chi phí** (domain, hosting, dịch vụ trả phí).

---

## 4. Quy ước Task ID, Thư mục `TASK/` & Nhánh Git

### 4.1 Cấu trúc Task ID & Thư mục `TASK/`
- Task ID cố định từ `A01`–`X11` (subtask dạng `C04.1`, `C04.2`; không đổi ID và không bỏ dependency trong `docs/PLAN TASK.md`).
- Trong `TASK/`:
  - `open`: `<ID> <Tiêu đề>.md` (chưa làm).
  - `inprogress`: `<ID> <Tiêu đề>.md` (đang làm `IN_PROGRESS` hoặc chờ review `IN_REVIEW` / `REQUEST_CHANGES`).
  - `done`: **`<ID> <Tiêu đề> (done).md`** (chỉ đổi tên sau khi Reviewer `APPROVED` và qua Gate nếu có).

### 4.2 Quy ước Nhánh Git & Commit
- **Nhánh chính:** `main`
- **Nhánh theo Task ID:**
  - Tài liệu / Thiết kế: `docs/<TASK_ID>-<mo-ta-ngan>`
  - Tính năng / Code mới: `feat/<TASK_ID>-<mo-ta-ngan>`
  - Sửa lỗi: `fix/<TASK_ID>-<mo-ta-ngan>` hoặc `fix/BUG-<xxx>-<mo-ta-ngan>`
  - Hạ tầng / CI / Docker: `chore/<TASK_ID>-<mo-ta-ngan>`
- **Commit:** `<type>(<TASK_ID>): <mô tả ngắn gọn>` (vd: `docs(A02): update multi-agent review workflow`).
- **Bảo mật:** Không commit `.env`, mật khẩu, API key; không `push --force` lên `main`.

---

## 5. Mẫu Báo cáo Bắt buộc

### 5.1 Báo cáo của Developer (`IN_REVIEW`)
1. Task ID & files đã tạo/sửa.
2. Đối chiếu từng AC.
3. Bằng chứng kiểm tra thực tế (commands + actual output hoặc đối chiếu tài liệu).
4. Rủi ro, giả định & điểm chưa verify.

### 5.2 Phán quyết của Reviewer (`APPROVED` / `REQUEST_CHANGES` / `BLOCKED`)
1. Files & `git diff` đã trực tiếp kiểm tra.
2. Kết quả kiểm thử độc lập (nếu có code/test) và kiểm tra từng AC.
3. Findings cụ thể (`Blocker` / `Major` / `Minor`) nếu `REQUEST_CHANGES` hoặc `BLOCKED`.
4. Lưu ý Gate cần Chủ dự án duyệt (nếu có).
