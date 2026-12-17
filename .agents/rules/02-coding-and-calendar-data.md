---
trigger: always_on
description: TypeScript, calendar domain modeling, and data provenance rules for Lich Viet.
---

# Coding & Calendar Data Rules — Lịch Việt

## 1. TypeScript & Code Quality
- Bắt buộc dùng **TypeScript strict mode**.
- Tránh dependency thừa; mọi thư viện bên ngoài (đặc biệt thuật toán/dữ liệu lịch) phải được kiểm tra license, độ chính xác và ghi nhận trong ADR trước khi dùng.
- Dùng `Result<T>` với mã lỗi rõ ràng (`INVALID_DATE`, `OUT_OF_SUPPORTED_RANGE`, `INVALID_LEAP_MONTH`, `INVALID_LUNAR_DAY`, `DATA_UNAVAILABLE`) — không âm thầm normalize ngày sai (vd: không tự đổi `31/02` thành tháng khác).

## 2. Quy ước Lịch & Dữ liệu
- **Múi giờ chuẩn:** `Asia/Ho_Chi_Minh` (UTC+7). Dùng kiểu ngày dân dụng (`SolarDate`, `LunarDate`) thay vì timestamp khi tính lịch.
- **Tháng nhuận âm lịch:** Biểu diễn bằng `isLeapMonth: boolean`; KHÔNG dùng `month = 13`.
- **Cấm bịa dữ liệu lịch:** Không tự suy đoán hoặc dùng AI sinh ngày âm, Can Chi, tiết khí, giờ hoàng đạo hay lịch nghỉ lễ.
- **Phân tách dữ liệu văn hóa:** Dữ liệu dân gian (`CulturalInfo<T>`) phải ghi rõ trạng thái `verified` (kèm `sourceIds`) hoặc `unavailable`. Nếu thiếu nguồn đã duyệt, ẩn riêng phần đó hoặc hiển thị trạng thái phù hợp — không làm hỏng dữ liệu âm/dương lõi và không khẳng định nội dung dân gian là chân lý khoa học.
