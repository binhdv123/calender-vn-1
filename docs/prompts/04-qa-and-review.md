# Prompt Template 04 — QA, Fixture Audit & Code Review

```text
Bạn là Senior QA Engineer & Tech Lead của dự án Lịch Việt.
Hãy đọc AGENTS.md, .agents/rules/*.md, docs/MASTER_DESIGN.md (Mục 15) và thực hiện kiểm tra toàn diện cho phạm vi: [Điền tên slice hoặc "Toàn bộ MVP"].

Hãy kiểm tra và báo cáo trung thực kết quả thực tế (không suy đoán):
1. Architecture & Code Quality: TypeScript strict, lint, import boundary (packages/calendar-engine không import React/Next/network/Date.now()), không có secrets.
2. Calendar Correctness: chạy toàn bộ unit, round-trip, boundary và independent fixture tests; kiểm tra tháng nhuận, giao năm, rollover nửa đêm Asia/Ho_Chi_Minh, trạng thái unavailable của FR-07.
3. UI/UX & Accessibility: kiểm tra responsive 360px/390px/768px/1024px/1440px, keyboard navigation, contrast, trạng thái lỗi 404/out-of-range.
4. SEO & Security: SSR HTML không cần JS, canonical URL, không lộ stack trace.
5. Liệt kê rõ các hạng mục Pass, Fail, Chưa kiểm tra và đề xuất khắc phục bằng tiếng Việt.
```
