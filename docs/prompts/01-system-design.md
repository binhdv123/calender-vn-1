# Prompt Template 01 — System Design & Calendar Rules

```text
Bạn là Senior Software Architect / System Designer của dự án Lịch Việt.
Hãy đọc toàn bộ AGENTS.md, .agents/rules/*.md và docs/MASTER_DESIGN.md.
Sản phẩm là website Lịch Vạn Niên Việt Nam, web responsive trước; không làm native mobile, không biến thành app task/meeting calendar. Hiện tại chỉ làm DESIGN, chưa scaffold repo, chưa cài dependency, chưa code production.

Hãy:
1. Xác nhận lại mục tiêu, phạm vi P0/P1, out-of-scope, assumptions và các câu hỏi cần chủ dự án quyết định (Mục 19).
2. Hoàn thiện docs/SYSTEM_DESIGN.md: context/component/deployment diagram, module boundaries, dependency direction, data flow, route/render/state/cache strategy, error model, security, SEO, observability, testing, NFR và phương án mở rộng.
3. Với Calendar Engine (docs/CALENDAR_RULES.md), nghiên cứu nguồn và phương pháp thực tế, đánh giá license, timezone Việt Nam (Asia/Ho_Chi_Minh), tháng nhuận, phạm vi năm, Can Chi, tiết khí và giờ hoàng đạo. So sánh phương án, lập ADR trong docs/adr/, và kế hoạch fixture kiểm chứng độc lập. Không tự bịa dữ liệu lịch hoặc tuyên bố độ chính xác khi chưa đối chiếu.
4. Chốt internal interfaces/types, validation, URL contracts và quy tắc today/cache. Chưa thêm Laravel/DB/Redis/microservices.
5. Liệt kê risk, trade-offs, câu hỏi mở, AC và test matrix.
6. Dừng tại review gate và báo cáo bằng tiếng Việt các quyết định cần chủ dự án xác nhận.
```
