# Workflow 04: Multi-Agent Development & AI Review Tự Động

**Mục tiêu:** Điều phối quy trình phát triển giữa **Coordinator**, **Developer Agent** và **Reviewer Agent** với context độc lập, tối đa 3 vòng review cho mỗi task.

## 1. Máy trạng thái (State Machine)

```text
TODO (open)
  ↓ (Coordinator kiểm tra DoR & dependency đã DONE)
IN_PROGRESS (inprogress)
  ↓ (Developer Agent thực hiện task + lập report + evidence)
IN_REVIEW (inprogress)
  ↓ (Reviewer Agent kiểm tra độc lập file, git diff, docs, AC, test)
  ├── APPROVED ──→ Coordinator cập nhật DONE (<ID> <Tiêu đề> (done).md) + task-log
  │                └── Chuyển task kế tiếp đủ dependency trong phạm vi Phase được phép
  │                    (Nếu là Gate bắt buộc → Dừng chờ Chủ dự án duyệt)
  ├── REQUEST_CHANGES (vòng 1..2) ──→ Developer sửa lỗi ──→ IN_REVIEW
  └── REQUEST_CHANGES (hết vòng 3) hoặc BLOCKED ──→ Dừng & báo Chủ dự án
```

## 2. Cách chạy bằng Antigravity Dynamic Workflow (`run_workflow`)

Script tái sử dụng đặt tại: [task_review_loop.py](./scripts/task_review_loop.py)

### Ví dụ gọi `run_workflow` cho 1 Task ID
```json
{
  "ScriptPath": "/home/pc00611/Documents/repo/calender/.agents/workflows/scripts/task_review_loop.py",
  "Description": "Multi-agent dev and review loop for Task A03",
  "Args": {
    "task_id": "A03",
    "max_rounds": 3,
    "mode": "dev_and_review"
  }
}
```
- `mode: "dev_and_review"`: Chạy vòng lặp Developer → Reviewer tối đa `max_rounds` (mặc định 3, yêu cầu `>= 1`).
- `mode: "review_only"`: Chỉ chạy Reviewer Agent kiểm tra độc lập một task đang ở `IN_REVIEW` (hữu ích khi Coordinator hoặc Developer vừa cập nhật xong và cần audit độc lập).
- **Kiểm tra cú pháp script `run_workflow`:** Vì script sử dụng top-level `await` theo chuẩn `run_workflow` của Antigravity, kiểm tra cú pháp bằng cờ `ast.PyCF_ALLOW_TOP_LEVEL_AWAIT`:
  ```bash
  python3 -c "import ast; compile(open('.agents/workflows/scripts/task_review_loop.py').read(), 'task_review_loop.py', 'exec', flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)"
  ```

## 3. Tự động chuyển task & Báo cáo Cuối Phase
- **Tự động chuyển task:** Khi một task thông thường đạt `APPROVED` → `DONE`, Coordinator tự động chuyển sang task kế tiếp đủ dependency trong Phase được phép mà không làm phiền Chủ dự án ở từng bước nhỏ.
- **Dừng ở mốc quan trọng:** Chủ dự án chỉ cần duyệt tại các Gate (`A04`, `S08`, `S15`, `U13`, `G02`, `C12`/`Q01`, `Q09`, `R03`, `R05`), khi cần tạo/duyệt ảnh UI/UX, hoặc khi có thay đổi scope/kiến trúc/chi phí/thao tác phá hủy dữ liệu.
- **Báo cáo tổng hợp cuối Phase:** Khi hoàn tất task cuối của mỗi Phase, AI xuất báo cáo tổng hợp vào `docs/reviews/phase-<X>-summary.md` để Chủ dự án nắm toàn bộ tiến độ trước khi duyệt sang Phase tiếp theo.
