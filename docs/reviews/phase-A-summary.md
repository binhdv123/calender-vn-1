# Báo cáo Tổng hợp Phase A — Khởi động & Requirement

- **Ngày lập:** 2026-12-17
- **Mục tiêu Phase A:** Chốt phạm vi MVP, quy định làm việc Multi-Agent cho AI, ma trận truy vết yêu cầu kiểm thử được và chính sách phát hành / câu hỏi mở.
- **Trạng thái Phase A:** **`DONE` (Exit Gate `A04` đã được Chủ dự án phê duyệt & Reviewer Agent `fd5592e1` xác nhận `APPROVED` ngày 2026-12-17; đã mở khóa Phase S).**
- **Ràng buộc thực thi:** Chưa scaffold source code, chưa cài dependency và chưa tạo DB thật (tuân thủ quy tắc trước Design Gate `G02`).

---

## 1. Tổng hợp Tiến độ 4 Task trong Phase A

| Task ID | Tiêu đề | Trạng thái | Reviewer Agent | Tài liệu đầu ra chính |
|---|---|---|---|---|
| `A01` | Chốt phạm vi MVP và mục tiêu sản phẩm | **`DONE`** *(Chủ dự án duyệt)* | N/A *(trước chuyển đổi)* | [docs/00-product-brief.md](../00-product-brief.md), [TASK/A01... (done).md](../../TASK/A01%20Ch%E1%BB%91t%20ph%E1%BA%A1m%20vi%20MVP%20v%C3%A0%20m%E1%BB%A5c%20ti%C3%AAu%20s%E1%BA%A3n%20ph%E1%BA%A9m%20(done).md) |
| `A02` | Lập quy ước quản lý dự án và AI | **`DONE`** | `APPROVED` *(Vòng 2/3)* | [AGENTS.md](../../AGENTS.md), [docs/project/workflow.md](../project/workflow.md), [.agents/agents/](../../.agents/agents/), [.agents/workflows/scripts/task_review_loop.py](../../.agents/workflows/scripts/task_review_loop.py), [TASK/A02... (done).md](../../TASK/A02%20L%E1%BA%ADp%20quy%20%C6%B0%E1%BB%9Bc%20qu%E1%BA%A3n%20l%C3%BD%20d%E1%BB%B1%20%C3%A1n%20v%C3%A0%20AI%20(done).md) |
| `A03` | Phân tích yêu cầu chi tiết và ma trận truy vết | **`DONE`** | `APPROVED` *(Vòng 1/3)* | [docs/requirements/traceability.md](../requirements/traceability.md), [TASK/A03... (done).md](../../TASK/A03%20Ph%C3%A2n%20t%C3%ADch%20y%C3%AAu%20c%E1%BA%A7u%20chi%20ti%E1%BA%BFt%20v%C3%A0%20ma%20tr%E1%BA%ADn%20truy%20v%E1%BA%BFt%20(done).md) |
| `A04` | Chốt release policy và câu hỏi mở *(Exit Gate)* | **`DONE`** *(Chủ dự án duyệt Gate `A04`)* | `APPROVED` *(Sau cập nhật Gate)* | [docs/adr/ADR-001-002-016.md](../adr/ADR-001-002-016.md), [docs/project/decision-log.md](../project/decision-log.md), [TASK/A04... (done).md](../../TASK/A04%20Ch%E1%BB%91t%20release%20policy%20v%C3%A0%20c%C3%A2u%20h%E1%BB%8Fi%20m%E1%BB%9F%20(done).md) |

---

## 2. Kết quả & Bằng chứng Kiểm tra Độc lập

1. **Quy trình Multi-Agent & Dynamic Workflow (`A02`):**
   - Đã kiểm chứng thực tế qua vòng lặp `Developer → Reviewer`: Vòng 1 Reviewer trả `REQUEST_CHANGES` (phát hiện lỗi `py_compile` với top-level `await`, thiếu validate `MAX_ROUNDS < 1` và trạng thái ở `TASK/README.md`); sau khi sửa, Vòng 2 đạt `APPROVED` (`compile(..., ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)` pass, bảo toàn 91/91 task ID, dependency và 8 gate bắt buộc trong `PLAN TASK.md`).
2. **Ma trận Truy vết Yêu cầu (`A03`):**
   - Đã chuẩn hóa `FR-01`–`FR-16`, `AC-01.1`–`AC-12.2`, phân loại dữ liệu (`DATA-CORE`, `DATA-REF`, `DATA-CULT`, `DATA-STATIC`, `DATA-STATE`), đặc tả `FR-07 Data Source Gate`, và ma trận bao phủ đủ `SCR-00`–`SCR-11`, `NFR-01`–`NFR-14`, `TC-001`–`TC-023`, `UX-F01`–`UX-F08` (`MISSING: []`, 421 dòng).
3. **Release Policy & Decision Log (`A04`):**
   - Đã phân định rõ trạng thái `Accepted` / `Proposed` / `TBD` cho toàn bộ 18 ADR (`ADR-001`–`ADR-016`, `ADR-DB-001`, `ADR-API-001`), gắn Owner cho 4 blockers (`BLK-01`–`BLK-04`) và 10 câu hỏi mở (`TBD-01`–`TBD-10`), không tự mặc định approve các đề xuất chưa chốt.

---

## 3. Blockers & Rủi ro Trọng tâm Chuyển tiếp sang Phase S / U

| Mã | Nội dung | Owner | Mốc giải quyết |
|---|---|---|---|
| `BLK-01` | Chính sách xử lý thiếu dữ liệu `FR-07` (`ADR-016`: Phương án A `unavailable`) | **Chủ dự án** | **`Resolved` (`Accepted` tại `A04`)** |
| `BLK-02` | Chọn nguồn thuật toán âm lịch Việt Nam, license, bộ fixture độc lập & phạm vi năm thực tế (`1900–2100` mục tiêu) | System Designer + Chủ dự án | `S01`, `S02`, `G02` |
| `BLK-03` | Quy ước chi tiết `FR-07` (Can Chi năm/tháng/ngày, tiết khí `UTC+7`, giờ Tý qua nửa đêm, nguồn) | System Designer + Chủ dự án | `S04`, `G02` |
| `BLK-04` | Nguồn ngày lễ chính thức & quy trình override lịch nghỉ hằng năm | System Designer + Chủ dự án | `S05`, `G02` |

---

## 4. Kết quả Phê duyệt của Chủ Dự án tại Exit Gate `A04` (2026-12-17)

1. **`ADR-016` — Phương án A (`Accepted`):** Phát hành lõi MVP khi đạt đầy đủ AC & kiểm chứng dữ liệu; các thành phần `FR-07` chỉ hiển thị khi đạt đủ điều kiện xác minh riêng.
2. **Dữ liệu & SEO:** Tách `DATA-CORE` và `DATA-CULT`, bắt buộc ghi nguồn + disclaimer tham khảo, áp dụng SEO có chọn lọc (`ADR-012`).
3. **Tên & Kênh liên hệ:** Giữ tên **Lịch Việt** (domain/logo chốt sau); dùng **email hỗ trợ** tại Footer & `SCR-07` (địa chỉ cụ thể chốt sau).
4. **Hạ tầng & Kiến trúc:** Chốt **VPS + Docker + Nginx**, **Docker-first** cho dev/test/deploy, giữ **Next.js Full-stack + TypeScript + MySQL** (không Laravel).
5. **Quy trình:** Tiếp tục áp dụng **Developer Agent + Reviewer Agent** review chéo tự động trong **Phase S**; không viết code production trước `G02`.
