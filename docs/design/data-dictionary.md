# Data Dictionary MVP (Không cần DB) — Lịch Việt

- **Task ID:** `S07`
- **Ngày lập:** `2026-12-17`
- **Trạng thái:** **`Proposed` (Chờ Reviewer Agent kiểm tra độc lập và Chủ dự án phê duyệt tại `S08` / `S15` / `G02`)**
- **Phạm vi Phase:** Design Phase trước `G02` — từ điển dữ liệu chi tiết (*Data Dictionary*) cho toàn bộ mô hình khái niệm và tệp tĩnh trong [data-model.md](./data-model.md); **không** scaffold code hay tạo database thật trước `G02`.
- **Tài liệu tham chiếu:**
  - [data-model.md](./data-model.md) *(đồng đầu ra của `S07`)*
  - [MASTER_DESIGN.md](../MASTER_DESIGN.md) (v1.2, §5.3, §5.5, §7.3)
  - [traceability.md](../requirements/traceability.md) (`A03` — phân loại `DATA-CORE`, `DATA-REF`, `DATA-CULT`, `DATA-STATE`)
  - [03-calendar-rules.md](../03-calendar-rules.md) (`S02`)
  - [calendar-engine.md](./calendar-engine.md) (`S03`)
  - [cultural-rules.md](./cultural-rules.md) (`S04`)
  - [holiday-rules.md](./holiday-rules.md) (`S05`)

---

## 1. Quy ước Ký hiệu & Phân tách Civil Date vs Timestamp

### 1.1 Cấu trúc 7 Cột Bắt buộc (`S07` AC 1)
Mọi thực thể trong tài liệu này được mô tả bằng đúng 7 thuộc tính:
1. **`Field`:** Tên trường chính xác theo hợp đồng TypeScript / JSON (`camelCase`).
2. **`Type`:** Kiểu TypeScript strict và định dạng chuẩn hóa (`integer`, `boolean`, `string`, `Civil Date`, `ISO Instant`, `enum`, object/array).
3. **`Range / Domain`:** Miền giá trị hợp lệ, enum hoặc độ dài/biên số học.
4. **`Required`:** `Yes` (bắt buộc luôn có mặt), `Optional` (có thể `undefined` hoặc bỏ qua key trong JSON theo `exactOptionalPropertyTypes`), `Conditional` (bắt buộc khi thỏa điều kiện kèm theo), `Nullable` (`T | null`).
5. **`Example`:** Giá trị mẫu cụ thể. **Quy ước chống bịa dữ liệu:** Mọi giá trị âm lịch/lễ sử dụng mốc đã trích dẫn có nguồn trong `S01`/`S05` (Tết `1985-01-21`, Tết `2007-02-17`, Thông báo `9441/TB-BNV` ngày `2026-02-16` = `29 tháng Chạp Ất Tỵ`, Luật `45/2019/QH14`), hoặc ghi nhãn **`[Minh họa cấu trúc]`** đối với các DTO tổng hợp chưa chạy qua bộ test `C03`–`C10`.
6. **`Constraint`:** Ràng buộc kiểm tra (`validate`), bất biến không normalize ngầm, quy tắc phụ thuộc liên trường.
7. **`Source`:** Phân loại dữ liệu (`DATA-CORE`, `DATA-REF`, `DATA-CULT`, `DATA-STATE`) và nguồn gốc tạo/lưu trữ dữ liệu.

### 1.2 Ký hiệu Thời gian Chuẩn (`AC 2` — Không trộn Civil Date & Timestamp)
- **`CivilDateObject` (`SolarDate` / `LunarDate`):** Ngày lịch dân dụng thuần cấu trúc `{ year, month, day }`, tính theo `Asia/Ho_Chi_Minh`, không mang giờ/offset/epoch.
- **`IsoCivilDate` (`YYYY-MM-DD`):** Chuỗi ngày lịch dân dụng thuần (`^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$`), **không** gắn `T...Z`.
- **`IsoInstantVn` (`YYYY-MM-DDTHH:mm:ss+07:00`):** Mốc thời điểm tuyệt đối ở múi giờ Việt Nam (dùng riêng cho `SolarTermInfo.transitionAt`).
- **`IsoInstantUtc` (`YYYY-MM-DDTHH:mm:ssZ`):** Mốc thời điểm tuyệt đối theo UTC (dùng riêng cho audit metadata phát hành `publishedAt`, `updatedAt`).

---

## 2. Computed Domain Models (`DATA-CORE` & `DATA-STATE`)

### 2.1 `SolarDate` (Ngày Dương lịch Dân dụng)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `year` | `number` (`integer`) | `minSolarYear .. maxSolarYear` (đề xuất `1901..2100`; riêng biên `LunarMonthOption` hoặc lỗi có thể nhận số nguyên bất kỳ để kiểm tra `OUT_OF_SUPPORTED_RANGE`) | `Yes` | `2026` | `Number.isSafeInteger(year)`; không float/NaN; không tự sửa năm ngoài biên | `DATA-CORE` — Input người dùng / `ClockAdapter` (`Asia/Ho_Chi_Minh`) / Engine `solar` |
| `month` | `number` (`integer`) | `1 .. 12` | `Yes` | `2` | `Number.isSafeInteger(month) && month >= 1 && month <= 12`; sai trả `INVALID_DATE` | `DATA-CORE` — Input / Engine `solar` |
| `day` | `number` (`integer`) | `1 .. daysInSolarMonth(year, month)` (`28`, `29`, `30`, hoặc `31`) | `Yes` | `16` | Nghiêm ngặt theo Gregorian leap year (`1900`, `2100` tháng 2 tối đa `28`; `2000`, `2024` tối đa `29`); cấm silent normalize `31/02`; không trộn timestamp | `DATA-CORE` — Input / Engine `solar` |

### 2.2 `LunarDate` (Ngày Âm lịch Việt Nam)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `year` | `number` (`integer`) | `[minSolarYear - 1 .. maxSolarYear]` (ví dụ `1900..2100` khi dải dương `1901..2100`) | `Yes` | `1985` *(Mùng 1 Tết Ất Sửu = `1985-01-21` dương, trích `S01`)* | `Number.isSafeInteger(year)`; cho phép `minSolarYear - 1` ở các ngày đầu tháng 1/2 dương trước Tết | `DATA-CORE` — Engine `lunar` (`solarToLunar`) / Input `SCR-05` |
| `month` | `number` (`integer`) | `1 .. 12` | `Yes` | `1` | **Cấm tuyệt đối `month = 13`**; ngoài `1..12` trả `INVALID_DATE` | `DATA-CORE` — Engine `lunar` / Input `SCR-05` |
| `day` | `number` (`integer`) | `1 .. 29` hoặc `1 .. 30` (tùy tháng đủ/thiếu) | `Yes` | `1` | `day <= daysInLunarMonth(year, month, isLeapMonth)`; nhập `30` cho tháng thiếu `29` ngày trả `INVALID_LUNAR_DAY` | `DATA-CORE` — Engine `lunar` / Input `SCR-05` |
| `isLeapMonth` | `boolean` | `true \| false` | `Yes` | `false` | `typeof isLeapMonth === "boolean"`; `true` chỉ hợp lệ khi `lunarYear` thực sự nhuận tháng `month` (`INVALID_LEAP_MONTH` nếu sai) | `DATA-CORE` — Engine `lunar` / Input `SCR-05` (`isLeapMonth=0\|1` bắt buộc) |

### 2.3 `Weekday` & `CalendarConfig` (`DATA-CORE` / `DATA-STATE`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| *(scalar)* `Weekday` | `number` (`union`) | `1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7` | `Yes` | `1` *(Thứ Hai)* | Chuẩn ISO & Quyết định `A01`: `1 = Thứ Hai` .. `7 = Chủ nhật`; tính từ `((jdn % 7) + 7) % 7 + 1` | `DATA-CORE` — Engine `solar.getWeekday` |
| `timezone` | `string` (`literal`) | `"Asia/Ho_Chi_Minh"` | `Yes` | `"Asia/Ho_Chi_Minh"` | Cố định theo `ADR-005` (`Accepted` tại `A01`) | `DATA-STATE` — Server `CalendarConfig` |
| `utcOffsetMinutes` | `number` (`literal`) | `420` | `Yes` | `420` | Khớp `UTC+7` (`7 * 60`); không DST | `DATA-STATE` — Server `CalendarConfig` |
| `weekStartsOn` | `number` (`literal`) | `1` | `Yes` | `1` | Tuần bắt đầu Thứ Hai (`Accepted` tại `A01`) | `DATA-STATE` — Server `CalendarConfig` |
| `minSolarYear` | `number` (`integer`) | `1900 .. 2100` (đề xuất `1901`) | `Yes` | `1901` | `minSolarYear <= maxSolarYear`; lấy từ `RuleVersion.supportedSolarRange` | `DATA-STATE` — `RuleVersion` / `CalendarConfig` |
| `maxSolarYear` | `number` (`integer`) | `1900 .. 2100` (đề xuất `2100`) | `Yes` | `2100` | `maxSolarYear >= minSolarYear` | `DATA-STATE` — `RuleVersion` / `CalendarConfig` |
| `astronomicalBufferYears` | `number` (`literal`) | `2` | `Yes` | `2` | Nội bộ tính Sóc/Đông chí trong `[minSolarYear - 2 .. maxSolarYear + 2]` (`ADR-006`) | `DATA-STATE` — Engine `CalendarConfig` |
| `engineVersion` | `string` | SemVer (`^\d+\.\d+\.\d+$`) | `Yes` | `"1.0.0"` *(minh họa)* | Gắn với release của `packages/calendar-engine` | `DATA-STATE` — Package metadata |
| `rulesVersion` | `string` | `^[a-z0-9-]+-\d{4}\.\d+(?:-[a-z0-9.]+)?$` | `Yes` | `"vn-cal-2026.1"` *(minh họa)* | Bắt buộc khớp `RuleSnapshot.rulesVersion` đang active | `DATA-REF` — `RuleVersion.version` |

### 2.4 `LunarMonthOption` (`DATA-CORE`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `lunarYear` | `number` (`integer`) | `[minSolarYear - 1 .. maxSolarYear]` | `Yes` | `2033` *(trích mốc `S01`/`S02`)* | Ngoài biên trả `OUT_OF_SUPPORTED_RANGE` | `DATA-CORE` — Engine `lunar.getLunarMonthOptions` |
| `month` | `number` (`integer`) | `1 .. 12` | `Yes` | `11` | Tháng nhuận giữ nguyên số tháng `1..12` của tháng chính liền trước | `DATA-CORE` — Engine `lunar` |
| `isLeapMonth` | `boolean` | `true \| false` | `Yes` | `true` | Chỉ một tháng có `isLeapMonth: true` trong chu kỳ Đông chí có 13 tháng | `DATA-CORE` — Engine `lunar` |
| `daysInMonth` | `number` (`union`) | `29 \| 30` | `Yes` | `29` *(minh họa độ dài)* | Tính theo hiệu số JDN dân dụng `UTC+7` giữa 2 ngày Sóc liên tiếp | `DATA-CORE` — Engine `lunar` |
| `label` | `string` | `"Tháng 1"` .. `"Tháng 12"` / `"Tháng X nhuận"` | `Yes` | `"Tháng 11 nhuận"` | Tiếng Việt chuẩn, luôn ghi rõ `"nhuận"` nếu `isLeapMonth === true` | `DATA-CORE` — Engine formatter |
| `solarStart` | `SolarDate` | `CivilDateObject` | `Yes` | `{ "year": 2033, "month": 12, "day": 22 }` *(trích `S01`/`S02`)* | Ngày dương tương ứng mùng `1` của tháng âm; không dùng timestamp | `DATA-CORE` — Engine `lunar` |
| `solarEnd` | `SolarDate` | `CivilDateObject` | `Yes` | `{ "year": 2034, "month": 1, "day": 19 }` *(trích `S01`/`S02`)* | `solarEnd = addSolarDays(solarStart, daysInMonth - 1)` | `DATA-CORE` — Engine `lunar` |
| `rangeCoverage` | `string` (`enum`) | `"full-in-range" \| "partial-in-range" \| "out-of-range"` | `Yes` | `"full-in-range"` | Xác định theo giao của `[solarStart, solarEnd]` với `[minSolarYear-01-01 .. maxSolarYear-12-31]` | `DATA-CORE` — Engine `lunar` (`S03`) |

### 2.5 `DayInfo` (`DATA-CORE` + `DATA-REF` + `DATA-CULT`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `solar` | `SolarDate` | Trong `[minSolarYear .. maxSolarYear]` | `Yes` | `{ "year": 2007, "month": 2, "day": 17 }` *(Tết 2007, `S01`)* | Phải pass `validateSolarDate`; thuần Civil Date | `DATA-CORE` — Engine `day` |
| `lunar` | `LunarDate` | `LunarDate` hợp lệ | `Yes` | `{ "year": 2007, "month": 1, "day": 1, "isLeapMonth": false }` | Khớp `solarToLunar(solar)` theo `UTC+7` | `DATA-CORE` — Engine `lunar` |
| `weekday` | `Weekday` | `1 .. 7` | `Yes` | `6` *(Thứ Bảy `2007-02-17`)* | Khớp `getWeekday(solar)` | `DATA-CORE` — Engine `solar` |
| `isToday` | `boolean` | `true \| false` | `Optional` | `false` | **Chỉ** gán tại Server Application Service (`CalendarService`) qua `ClockAdapter` (`Asia/Ho_Chi_Minh`); Engine thuần không tự gán | `DATA-STATE` — `CalendarService` (`S03`/`S06`) |
| `canChi` | `CulturalInfo<CanChi>` | `verified \| unavailable` | `Yes` | `{ "status": "unavailable", "reason": "..." }` | Mặc định `unavailable` trước Gate `FR-07`; không làm lỗi `solar`/`lunar` | `DATA-CULT` — Engine `can-chi` (`S04`) |
| `solarTerm` | `CulturalInfo<SolarTermInfo>` | `verified \| unavailable` | `Yes` | `{ "status": "unavailable", "reason": "..." }` | Mặc định `unavailable` trước Gate `FR-07` | `DATA-CULT` — Engine `solar-terms` (`S04`) |
| `auspiciousHours` | `CulturalInfo<HourRange[]>` | `verified \| unavailable` | `Yes` | `{ "status": "unavailable", "reason": "..." }` | Khi `verified`, mảng `value` bắt buộc có đúng `13` segment phủ `[0, 1440)` | `DATA-CULT` — Engine `culture` (`S04`) |
| `holidays` | `HolidayOccurrence[]` | `0 .. N` phần tử | `Yes` | `[]` hoặc danh sách đã sort | Chỉ chứa bản ghi từ rule `published` có `sourceIds` hợp lệ; rỗng là `[]` hợp lệ | `DATA-REF` — Engine `holidays` (`S05`) |
| `rulesVersion` | `string` | Khớp `RuleSnapshot.rulesVersion` | `Yes` | `"vn-cal-2026.1"` *(minh họa)* | Đồng nhất một phiên bản trong toàn bộ `DayInfo` | `DATA-REF` — `RuleSnapshot` |

### 2.6 `MonthGrid` & `MonthCell` (`DATA-CORE` + `DATA-REF`)

#### `MonthGrid`
| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `year` | `number` (`integer`) | `minSolarYear .. maxSolarYear` | `Yes` | `2026` | Validate năm hợp lệ trong range | `DATA-CORE` — Engine `month` |
| `month` | `number` (`integer`) | `1 .. 12` | `Yes` | `2` | `1..12` nguyên; ngoài trả `INVALID_DATE` | `DATA-CORE` — Engine `month` |
| `weekStartsOn` | `number` (`literal`) | `1` | `Yes` | `1` | Cố định Thứ Hai (`A01`) | `DATA-CORE` — `CalendarConfig` |
| `weeks` | `MonthCell[][]` | `4 .. 6` tuần; mỗi tuần đúng `7` `MonthCell` | `Yes` | `[[...7 cells...], ...]` | Tổng số ô chia hết cho `7` (`28`, `35` hoặc `42`); không thiếu hoặc lặp ngày dương | `DATA-CORE` — Engine `month` |
| `rulesVersion` | `string` | Khớp `RuleSnapshot.rulesVersion` | `Yes` | `"vn-cal-2026.1"` *(minh họa)* | Dùng làm cache key `(year, month, rulesVersion)` | `DATA-REF` — `RuleSnapshot` |

#### `MonthCell`
| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `solar` | `SolarDate` | Có thể thuộc `minSolarYear - 1` hoặc `maxSolarYear + 1` nếu là ô ngoài biên của tháng `01/minSolarYear` hoặc `12/maxSolarYear` | `Yes` | `{ "year": 2026, "month": 2, "day": 16 }` | Thuần Civil Date; dù ngoài biên vẫn mang `SolarDate` Gregorian đúng để dựng đủ 7 cột | `DATA-CORE` — Engine `month` |
| `lunar` | `LunarDate \| null` | `LunarDate` hoặc `null` | `Nullable` (`Yes` với `null` khi ngoài range) | `null` *(nếu `isInSupportedRange === false`)* | Bắt buộc `null` khi `isInSupportedRange === false`; bắt buộc khác `null` khi `isInSupportedRange === true` | `DATA-CORE` — Engine `lunar` |
| `weekday` | `Weekday` | `1 .. 7` | `Yes` | `1` | Phải khớp vị trí cột `0..6` (`weekday - 1`) trong hàng tuần | `DATA-CORE` — Engine `solar` |
| `isCurrentMonth` | `boolean` | `true \| false` | `Yes` | `true` | `solar.year === grid.year && solar.month === grid.month` | `DATA-CORE` — Engine `month` |
| `isInSupportedRange` | `boolean` | `true \| false` | `Yes` | `true` | `solar.year >= minSolarYear && solar.year <= maxSolarYear` | `DATA-CORE` — Engine `month` |
| `isBoundaryDisabled` | `boolean` | `true \| false` | `Yes` | `false` | Bắt buộc bằng `!isInSupportedRange`; UI không tạo link điều hướng nếu `true` | `DATA-CORE` — Engine `month` |
| `holidays` | `HolidayOccurrence[]` | `0 .. N` phần tử | `Yes` | `[]` | Rỗng `[]` nếu `isInSupportedRange === false` | `DATA-REF` — Engine `holidays` |
| `hasHoliday` | `boolean` | `true \| false` | `Yes` | `false` | `holidays.length > 0` | `DATA-REF` — Engine `month` |

### 2.7 `YearOverview` & `YearMonthSummary` (`DATA-CORE` + `DATA-REF`)

#### `YearOverview`
| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `year` | `number` (`integer`) | `minSolarYear .. maxSolarYear` | `Yes` | `2026` | Ngoài phạm vi trả `OUT_OF_SUPPORTED_RANGE` | `DATA-CORE` — Engine `year` |
| `isSolarLeapYear` | `boolean` | `true \| false` | `Yes` | `false` | `(year % 4 === 0 && year % 100 !== 0) || (year % 400 === 0)` | `DATA-CORE` — Engine `solar` |
| `months` | `YearMonthSummary[]` | Đúng `12` phần tử (`month` `1..12` tăng dần) | `Yes` | `[...12 items...]` | Không được gọi `getDayInfo` 365/366 lần (chống N+1, `S03`) | `DATA-CORE` — Engine `year` |
| `majorHolidays` | `HolidayOccurrence[]` | Lọc theo `significance === "major" \|\| category === "public-holiday"` | `Yes` | `[...]` | Loại bỏ `monthly-observance` (Mùng 1 / Rằm) để không làm nhiễu overview (`S05`) | `DATA-REF` — Engine `holidays` |
| `rulesVersion` | `string` | Khớp `RuleSnapshot.rulesVersion` | `Yes` | `"vn-cal-2026.1"` *(minh họa)* | Đồng bộ cache version | `DATA-REF` — `RuleSnapshot` |

#### `YearMonthSummary`
| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `month` | `number` (`integer`) | `1 .. 12` | `Yes` | `2` | Đúng thứ tự `1..12` trong `YearOverview.months` | `DATA-CORE` — Engine `year` |
| `firstWeekday` | `Weekday` | `1 .. 7` | `Yes` | `7` *(01/02/2026 là Chủ nhật)* | Khớp `getWeekday({ year, month, day: 1 })` | `DATA-CORE` — Engine `solar` |
| `daysInMonth` | `number` (`union`) | `28 \| 29 \| 30 \| 31` | `Yes` | `28` | Khớp `daysInSolarMonth(year, month)` | `DATA-CORE` — Engine `solar` |
| `holidayDates` | `SolarDate[]` | Các mốc ngày dương trong tháng thuộc `majorHolidays` | `Yes` | `[{ "year": 2026, "month": 2, "day": 16 }, ...]` *(minh họa từ `9441/TB-BNV`)* | Đã dedup theo ngày dương và sort tăng dần; thuần `SolarDate` | `DATA-REF` — Engine `year` |

### 2.8 `Result<T>` & `CalendarError` (`DATA-STATE`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `ok` | `boolean` | `true \| false` | `Yes` | `false` | Discriminated union tag | `DATA-STATE` — Engine `domain` |
| `data` | `T` | Bất kỳ DTO hợp lệ | `Conditional` (`ok === true`) | `{ ... }` | Chỉ tồn tại khi `ok === true` | `DATA-STATE` — Engine `domain` |
| `code` | `CalendarErrorCode` | `"INVALID_DATE" \| "OUT_OF_SUPPORTED_RANGE" \| "INVALID_LEAP_MONTH" \| "INVALID_LUNAR_DAY" \| "DATA_UNAVAILABLE"` | `Conditional` (`ok === false`) | `"INVALID_DATE"` | Thứ tự ưu tiên: `INVALID_DATE` kiểm tra trước `OUT_OF_SUPPORTED_RANGE` (`S03`) | `DATA-STATE` — Engine `domain` |
| `message` | `string` | Chuỗi tiếng Việt an toàn, `>= 1` ký tự | `Conditional` (`ok === false`) | `"Ngày dương lịch không tồn tại."` | **Cấm** chứa stack trace, đường dẫn file server hoặc SQL | `DATA-STATE` — Engine `domain` |
| `field` | `CalendarInputField` | `"year" \| "month" \| "day" \| "isLeapMonth" \| "date" \| "range"` | `Optional` | `"day"` | Dùng cho `SCR-05` & `/api/v1` HTTP `422` gắn lỗi đúng input (`S11`) | `DATA-STATE` — Engine `domain` |
| `details` | `Record<string, string \| number \| boolean>` | Metadata phạm vi/giá trị an toàn | `Optional` | `{ "minSolarYear": 1901, "maxSolarYear": 2100 }` | Không chứa PII hay thông tin nhạy cảm | `DATA-STATE` — Engine `domain` |

---

## 3. Cultural Models (`DATA-CULT` / `FR-07` — Có điều kiện)

### 3.1 `CulturalInfo<T>` (Wrapper Gate `ADR-016`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `status` | `string` (`enum`) | `"verified" \| "unavailable"` | `Yes` | `"unavailable"` | Mặc định `"unavailable"` trước Gate `S04`/`C07`–`C09`/`G02` | `DATA-CULT` — `ADR-016` / Engine |
| `value` | `T` | `CanChi \| SolarTermInfo \| HourRange[]` | `Conditional` (`status === "verified"`) | `{ ... }` | Cấm trả chuỗi rỗng hoặc giá trị giả khi chưa verify | `DATA-CULT` — Engine `FR-07` |
| `sourceIds` | `string[]` | Mảng `RuleSource.id`, `minItems: 1` | `Conditional` (`status === "verified"`) | `["src-hko-solar-terms"]` | Mọi ID phải tồn tại trong `RuleSnapshot.sources` với `status === "published"` | `DATA-CULT` — `RuleSnapshot` |
| `rulesVersion` | `string` | Khớp `RuleSnapshot.rulesVersion` | `Conditional` (`status === "verified"`) | `"vn-cal-2026.1"` *(minh họa)* | Đồng bộ phiên bản quy tắc đang active | `DATA-CULT` — `RuleSnapshot` |
| `reason` | `string` | Chuỗi tiếng Việt giải thích trung tính | `Conditional` (`status === "unavailable"`) | `"Quy tắc hoặc nguồn dữ liệu mục này chưa được phê duyệt công bố trong phiên bản hiện tại."` | Chỉ có mặt khi `status === "unavailable"` | `DATA-CULT` — Engine `FR-07` |

### 3.2 `CanChi` (`DATA-CULT`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `year` | `string` | 60 cặp Lục Thập Hoa Giáp (`"<Can> <Chi>"`) | `Yes` | `"Bính Ngọ"` *(minh họa tên theo `lunar.year = 2026`, chờ verify `C07`)* | Phải thỏa `canIndex % 2 === chiIndex % 2`; theo 1 `conventionId` duy nhất | `DATA-CULT` — Engine `can-chi` (`S04`) |
| `month` | `string` | 60 cặp Lục Thập Hoa Giáp (`"<Can> <Chi>"`) | `Yes` | `"Canh Dần"` *(minh họa theo Ngũ Hổ Độn Hệ A, chờ verify `C07`)* | Không trộn Hệ A (`lunar.month`) và Hệ B (Tiết khí) trong cùng `rulesVersion` | `DATA-CULT` — Engine `can-chi` (`S04`) |
| `day` | `string` | 60 cặp Lục Thập Hoa Giáp (`"<Can> <Chi>"`) | `Yes` | `"Giáp Tý"` *(minh họa format)* | Tính theo JDN thuần: `can=(jdn+9)%10`, `chi=(jdn+1)%12`; đổi lúc `00:00 UTC+7` | `DATA-CULT` — Engine `can-chi` (`S04`) |
| `conventionId` | `string` | `"vn-canchi-tet-lunar-v1" \| "vn-canchi-tietkhi-v1"` | `Yes` | `"vn-canchi-tet-lunar-v1"` | Khớp `CulturalRuleSet.canChi.conventionId` | `DATA-CULT` — `CulturalRuleSet` (`S04`) |

### 3.3 `SolarTermInfo` (`DATA-CULT` — Đã đồng bộ 2 optional fields từ `S04`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `name` | `string` | 1 trong 24 tên tiếng Việt chuẩn tại `cultural-rules.md` §3.2 (`"Xuân phân"`..`"Kinh trập"`) | `Yes` | `"Đông chí"` *(minh họa tên chuẩn)* | Nếu `isTransitionDay === true` → tên **tiết mới**; nếu `false` → tiết gần nhất đã bắt đầu | `DATA-CULT` — Engine `solar-terms` (`S04`) |
| `isTransitionDay` | `boolean` | `true \| false` | `Yes` | `false` | `true` khi `jdnUtc7(event) === jdn(day)` | `DATA-CULT` — Engine `solar-terms` (`S04`) |
| `transitionAt` | `string` (`IsoInstantVn`) | `^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+07:00$` | `Conditional` (`isTransitionDay === true`) | `"2026-12-22T04:50:00+07:00"` *(Minh họa cấu trúc format — chưa verify C08)* | **Bắt buộc offset `+07:00`**; phần `YYYY-MM-DD` phải trùng `DayInfo.solar`; `undefined` khi `isTransitionDay === false` | `DATA-CULT` — `AstronomyProvider` (`UT + 7h`) |
| `previousTermName` | `string` | 1 trong 24 tên tiếng Việt chuẩn (`S04`) | `Optional` | `"Đại tuyết"` *(minh họa)* | Chỉ có khi `isTransitionDay === true`, chỉ tiết hiệu lực từ `00:00` đến trước `transitionAt` | `DATA-CULT` — Engine `solar-terms` (`S04` sync) |
| `startedOn` | `SolarDate` (`CivilDateObject`) | `SolarDate` hợp lệ | `Optional` | `{ "year": 2026, "month": 12, "day": 7 }` *(Minh họa cấu trúc)* | Thuần `SolarDate` (Civil Date), không dùng timestamp | `DATA-CULT` — Engine `solar-terms` (`S04` sync) |

### 3.4 `HourRange` (`DATA-CULT` — Đã đồng bộ 2 optional fields từ `S04`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `startMinute` | `number` (`integer`) | `0 .. 1439` | `Yes` | `0` | `startMinute < endMinuteExclusive`; phần tử `[0]` bắt buộc `0`; nối tiếp liên tục | `DATA-CULT` — Engine `culture` (`S04`) |
| `endMinuteExclusive` | `number` (`integer`) | `1 .. 1440` | `Yes` | `60` | Cấm `> 1440`; phần tử `[12]` bắt buộc `1440`; tổng 13 segment phủ kín `1440` phút | `DATA-CULT` — Engine `culture` (`S04`) |
| `chiName` | `string` | `"Tý" \| "Sửu" \| "Dần" \| "Mão" \| "Thìn" \| "Tỵ" \| "Ngọ" \| "Mùi" \| "Thân" \| "Dậu" \| "Tuất" \| "Hợi"` | `Yes` | `"Tý"` | Khớp bảng 12 Địa Chi chuẩn `S04` | `DATA-CULT` — Engine `culture` |
| `label` | `string` | `"<Chi> (HH:MM–HH:MM)"` | `Yes` | `"Tý (00:00–01:00)"` | Định dạng nhất quán giờ dân dụng `00:00`–`24:00` `UTC+7` | `DATA-CULT` — Engine `culture` |
| `type` | `string` (`enum`) | `"good" \| "other"` | `Yes` | `"good"` | `"good"` = Hoàng đạo, `"other"` = Hắc đạo; tra theo `H1` hoặc `H2` đã duyệt | `DATA-CULT` — `CulturalRuleSet` (`S04`) |
| `hourGroupKey` | `string` | `"ty" \| "suu" \| "dan" \| "mao" \| "thin" \| "ti" \| "ngo" \| "mui" \| "than" \| "dau" \| "tuat" \| "hoi"` | `Optional` | `"ty"` | Liên kết 2 segment `Tý (00:00–01:00)` và `Tý (23:00–24:00)` cùng khóa `"ty"` | `DATA-CULT` — Engine `culture` (`S04` sync) |
| `segmentRole` | `string` (`enum`) | `"after-midnight" \| "before-midnight" \| "full"` | `Optional` | `"after-midnight"` | `"after-midnight"` cho `[0,60)`, `"before-midnight"` cho `[1380,1440)`, `"full"` cho 11 canh giờ còn lại | `DATA-CULT` — Engine `culture` (`S04` sync) |

### 3.5 `CulturalRuleSet` (`cultural-rules.json` — `DATA-CULT` / `DATA-REF`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `version` *(header `rulesVersion`)* | `string` | `^[a-z0-9-]+-\d{4}\.\d+(?:-[a-z0-9.]+)?$` | `Yes` | `"vn-cal-2026.1"` *(minh họa)* | Khớp `RuleVersion.version` | `DATA-REF` — `cultural-rules.json` |
| `status` | `RuleLifecycleStatus` | `"draft" \| "published" \| "retired"` | `Yes` | `"draft"` | Bản `draft`/`retired` bị chặn → mọi mục `FR-07` trả `unavailable` | `DATA-REF` — `cultural-rules.json` |
| `canChi.enabled` | `boolean` | `true \| false` | `Yes` | `false` | Chỉ `true` khi `canChi.conventionId !== null` và `canChi.sourceIds.length >= 1` | `DATA-CULT` — `CulturalRuleSet` |
| `canChi.conventionId` | `string \| null` | `"vn-canchi-tet-lunar-v1" \| "vn-canchi-tietkhi-v1" \| null` | `Nullable` (`Yes`) | `null` | Bắt buộc khác `null` nếu `canChi.enabled === true` | `DATA-CULT` — `ADR-008` |
| `canChi.sourceIds` | `string[]` | Mảng `RuleSource.id` (`^src-[a-z0-9-]+$`) | `Yes` | `[]` | Bắt buộc `>= 1` `published` source khi `enabled === true` | `DATA-REF` — `sources.json` |
| `solarTerm.enabled` | `boolean` | `true \| false` | `Yes` | `false` | Chỉ `true` khi `sourceIds.length >= 1` | `DATA-CULT` — `CulturalRuleSet` |
| `solarTerm.astronomyProviderId` | `string` | Non-empty string | `Yes` | `"astronomy-engine-2.1.19"` | Khớp `AstronomyProvider.providerId` | `DATA-CULT` — `ADR-007` |
| `solarTerm.sourceIds` | `string[]` | Mảng `RuleSource.id` | `Yes` | `[]` | Bắt buộc `>= 1` `published` source khi `enabled === true` | `DATA-REF` — `sources.json` |
| `auspiciousHours.enabled` | `boolean` | `true \| false` | `Yes` | `false` | Chỉ `true` khi `midnightConvention !== null`, `sourceIds.length >= 1` và `disclaimer` hợp lệ | `DATA-CULT` — `CulturalRuleSet` |
| `auspiciousHours.midnightConvention` | `string \| null` | `"H1-civil-day" \| "H2-next-day-da-ty" \| null` | `Nullable` (`Yes`) | `null` | Chốt tại `S15`/`G02` (`D-S04-02`) | `DATA-CULT` — `ADR-008` |
| `auspiciousHours.disclaimer` | `string` | Chuỗi không rỗng | `Yes` | `"Thông tin ngày tốt, giờ tốt dựa trên quan niệm văn hóa dân gian, chỉ mang tính tham khảo."` | Bắt buộc giữ nguyên văn quy định ở `MASTER_DESIGN.md` §3 (`FR-07`) | `DATA-CULT` — `MASTER_DESIGN.md` |
| `auspiciousHours.sourceIds` | `string[]` | Mảng `RuleSource.id` | `Yes` | `[]` | Bắt buộc `>= 1` `published` source khi `enabled === true` | `DATA-REF` — `sources.json` |

---

## 4. Reference, Versioning & Provenance Models (`DATA-REF`)

### 4.1 `ReleaseManifest` (`manifest.json`) & `RuleVersion`

#### `ReleaseManifest` (`manifest.json` top-level)
| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `schemaVersion` | `string` | SemVer (`^\d+\.\d+\.\d+$`) | `Yes` | `"1.0.0"` | Phiên bản schema của `manifest.json` | `DATA-REF` — `manifest.json` |
| `activeVersion` | `string` | Tồn tại trong `versions[].version` | `Yes` | `"vn-cal-2026.1"` *(minh họa)* | Ở runtime production, `RuleVersion` được trỏ tới phải có `status === "published"` | `DATA-REF` — `manifest.json` |
| `updatedAt` | `string` (`IsoInstantUtc`) | `YYYY-MM-DDTHH:mm:ssZ` | `Yes` | `"2026-12-17T00:00:00Z"` | Audit timestamp cập nhật manifest | `DATA-STATE` — `manifest.json` |
| `versions` | `RuleVersion[]` | `minItems: 1` | `Yes` | `[...]` | Không trùng `version`; mọi version `"published"` phải bất biến | `DATA-REF` — `manifest.json` |

#### `RuleVersion` (Phần tử trong `manifest.json.versions[]`)
| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `version` | `string` | `^[a-z0-9-]+-\d{4}\.\d+(?:-[a-z0-9.]+)?$` | `Yes` | `"vn-cal-2026.1"` *(minh họa)* | Duy nhất toàn cục; dùng làm tên thư mục `versions/<version>/` | `DATA-REF` — `manifest.json` |
| `schemaVersion` | `string` | SemVer (`^\d+\.\d+\.\d+$`) | `Yes` | `"1.0.0"` | Phải khớp `schemaVersion` của các file JSON con trong `versions/<version>/` | `DATA-REF` — `manifest.json` |
| `engineCompatibility` | `string` | SemVer range | `Yes` | `">=1.0.0 <2.0.0"` | `FileRuleRepository` đối chiếu với `CalendarConfig.engineVersion` | `DATA-REF` — `manifest.json` |
| `status` | `RuleLifecycleStatus` | `"draft" \| "published" \| "retired"` | `Yes` | `"published"` | Bản `draft`/`retired` không được chọn làm snapshot public production | `DATA-REF` — `manifest.json` |
| `checksum` | `string` | `^sha256:[a-f0-9]{64}$` | `Yes` | `"sha256:0000...0000"` *(minh họa)* | SHA-256 tổng hợp của tập `files` trong thư mục version | `DATA-REF` — CLI validator (`F03`) |
| `files` | `Record<string, string>` | Map `<relativePath> -> sha256:<64-hex>` | `Yes` | `{ "sources.json": "sha256:1111...", ... }` | Bắt buộc có `sources.json`, `holiday-rules.json`, `cultural-rules.json` và mọi file `holiday-overrides/*.json` | `DATA-REF` — CLI validator (`F03`) |
| `supportedSolarRange` | `{ minSolarYear: number; maxSolarYear: number }` | `1900 .. 2100`, `min <= max` | `Yes` | `{ "minSolarYear": 1901, "maxSolarYear": 2100 }` | Đề xuất thiết kế `S02`; không dùng thay thế `verifiedSolarRange` | `DATA-REF` — `manifest.json` |
| `verifiedSolarRange` | `{ minSolarYear: number; maxSolarYear: number } \| null` | `null` hoặc nằm trong `supportedSolarRange` | `Nullable` (`Yes`) | `null` | **Bắt buộc `null`** trước khi pass 100% fixture độc lập `C03`–`C05` & `Q01` | `DATA-REF` — `ADR-006` |
| `publishedAt` | `string` (`IsoInstantUtc`) | `YYYY-MM-DDTHH:mm:ssZ` | `Conditional` (`status === "published"`) | `"2026-12-17T10:00:00Z"` *(minh họa)* | Audit timestamp phát hành; không phải civil date lịch | `DATA-STATE` — `manifest.json` |
| `changelog` | `string` | Non-empty string | `Yes` | `"Khởi tạo bộ quy tắc lễ theo BLLĐ 2019."` *(minh họa)* | Mô tả thay đổi dữ liệu giữa các bản phát hành | `DATA-REF` — `manifest.json` |
| `sourceIds` | `string[]` | `minItems: 1`, `^src-[a-z0-9-]+$` | `Yes` | `["src-vn-labor-code-2019"]` | Danh sách nguồn chính của đợt phát hành | `DATA-REF` — `sources.json` |

### 4.2 `RuleSource` (`sources.json` — Đã hợp nhất `S03` + `S05` + `S07`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `id` | `string` | `^src-[a-z0-9-]+$` | `Yes` | `"src-vn-labor-code-2019"` | Duy nhất trong `sources.json`; dùng làm khóa tham chiếu `sourceIds[]` | `DATA-REF` — `sources.json` (`S05`) |
| `sourceKey` | `string` | `^src-[a-z0-9-]+$` | `Yes` | `"src-vn-labor-code-2019"` | Khóa định danh nghiệp vụ ổn định qua các version (chuẩn bị 1-1 cho `rule_sources.source_key` ở `S09`/`S10`) | `DATA-REF` — `sources.json` (`S07` sync) |
| `title` | `string` | `length >= 3` | `Yes` | `"Bộ luật Lao động năm 2019 (Điều 112 — Nghỉ lễ, tết)"` | Tên chính xác văn bản pháp luật, nguồn thiên văn hoặc ấn phẩm | `DATA-REF` — `sources.json` (`S05`) |
| `publisher` | `string` | `length >= 2` | `Yes` | `"Quốc hội nước CHXHCN Việt Nam"` | Cơ quan ban hành, tác giả hoặc tổ chức chủ quản | `DATA-REF` — `sources.json` (`S05`) |
| `sourceType` | `RuleSourceType` (`enum`) | `"legal-statute" \| "gov-announcement" \| "astronomical-ephemeris" \| "editorial-reference"` | `Yes` | `"legal-statute"` | Phân loại pháp lý nguồn để kiểm soát quyền sử dụng | `DATA-REF` — `sources.json` (`S05`/`S07`) |
| `version` | `string` | Non-empty string | `Yes` | `"45/2019/QH14"` | Số hiệu văn bản, version thư viện hoặc phiên bản biên tập | `DATA-REF` — `sources.json` (`S05`) |
| `license` | `string` | `length >= 3` | `Yes` | `"Văn bản quy phạm pháp luật công khai"` | Ghi rõ điều khoản cho phép sử dụng / đối chiếu (`S01`, `S05`) | `DATA-REF` — `sources.json` (`S03`/`S05`) |
| `reference` | `string` | URL `https://...` hoặc trích dẫn sách/tài liệu | `Optional` | `"https://chinhphu.vn"` | Không dùng link giả hoặc URL nội bộ máy dev | `DATA-REF` — `sources.json` (`S05`) |
| `accessedAt` | `string` (`IsoCivilDate`) | `YYYY-MM-DD` | `Yes` | `"2026-12-17"` | Ngày kiểm tra/truy cập nguồn thực tế; Civil Date string | `DATA-REF` — `sources.json` (`S05`) |
| `reviewedAt` | `string` (`IsoCivilDate`) | `YYYY-MM-DD` | `Optional` (Bắt buộc nếu `status === "published"`) | `"2026-12-17"` | Civil Date string, `reviewedAt >= accessedAt` | `DATA-REF` — `sources.json` (`S03`/`S05`) |
| `reviewedBy` | `string` | Non-empty string | `Optional` | `"Owner / Reviewer"` *(minh họa)* | Người hoặc phiên nghiệm thu duyệt nguồn | `DATA-REF` — `sources.json` (`S05`) |
| `status` | `RuleLifecycleStatus` | `"draft" \| "published" \| "retired"` | `Yes` | `"published"` | Rule `published` **không được** chỉ tới nguồn `draft` hoặc `retired` | `DATA-REF` — `sources.json` (`S05`) |

### 4.3 `HolidayRule` (`holiday-rules.json`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `id` | `string` | `^[a-z0-9-]+$` | `Yes` | `"rule-hung-kings-v1"` | Duy nhất trong `holiday-rules.json` | `DATA-REF` — `holiday-rules.json` |
| `ruleKey` | `string` | `^[a-z0-9-]+$` | `Yes` | `"vn-gio-to-hung-vuong"` | Khóa nghiệp vụ ổn định qua các version; không trùng giữa 2 rule cùng `status === "published"` | `DATA-REF` — `holiday-rules.json` |
| `title` | `string` | Non-empty tiếng Việt | `Yes` | `"Giỗ Tổ Hùng Vương"` | Tên hiển thị chuẩn, tự biên tập hoặc theo văn bản Nhà nước | `DATA-REF` — `holiday-rules.json` |
| `shortNote` | `string` | Chuỗi 1 câu ngắn | `Optional` | `"Ngày Quốc lễ tưởng niệm các Vua Hùng (mùng 10 tháng 3 âm lịch)."` | Cấm copy-paste bài viết từ website lịch khác | `DATA-REF` — `holiday-rules.json` |
| `basis` | `string` (`enum`) | `"solar" \| "lunar"` | `Yes` | `"lunar"` | Nếu `recurrence === "lunar-monthly"`, `basis` bắt buộc `"lunar"` | `DATA-REF` — `holiday-rules.json` |
| `recurrence` | `string` (`enum`) | `"annual" \| "lunar-monthly"` | `Yes` | `"annual"` | `"lunar-monthly"` dùng cho Mùng 1 (`day=1`) và Rằm (`day=15`) | `DATA-REF` — `holiday-rules.json` |
| `month` | `number \| null` | `1 .. 12` (khi `"annual"`) hoặc `null` (khi `"lunar-monthly"`) | `Nullable` (`Yes`) | `3` | **Cấm `month = 13`**; `annual` bắt buộc `1..12` | `DATA-REF` — `holiday-rules.json` |
| `day` | `number` (`integer`) | `1 .. 31` (`solar`) hoặc `1 .. 30` (`lunar`) | `Yes` | `10` | Không tự động nắn `30` thành `29` nếu tháng âm thiếu | `DATA-REF` — `holiday-rules.json` |
| `category` | `HolidayCategory` | `"public-holiday" \| "commemoration" \| "tradition"` | `Yes` | `"public-holiday"` | Phân tách rành mạch theo `AC-06` (`S05`) | `DATA-REF` — `holiday-rules.json` |
| `leapMonthPolicy` | `LeapMonthPolicy` | `"regular-only" \| "leap-only" \| "both"` | `Yes` | `"regular-only"` | Mặc định `"regular-only"` cho lễ âm; bỏ qua với `basis: "solar"` | `DATA-REF` — `holiday-rules.json` |
| `significance` | `HolidaySignificance` | `"major" \| "standard" \| "monthly-observance"` | `Yes` | `"major"` | `YearOverview.majorHolidays` chỉ lấy `"major"` hoặc `"public-holiday"` | `DATA-REF` — `holiday-rules.json` |
| `isOfficialDayOff` | `boolean` | `true \| false` | `Yes` | `true` | Nếu `category !== "public-holiday"` → **bắt buộc `false`** | `DATA-REF` — Luật Lao động / `S05` |
| `effectiveFromYear` | `number` (`integer`) | `1900 .. 2100` | `Optional` | `2007` *(Luật `74/2006/QH11`)* | Năm dương lịch bắt đầu hiệu lực (inclusive) | `DATA-REF` — `holiday-rules.json` |
| `effectiveToYear` | `number` (`integer`) | `1900 .. 2100` | `Optional` | `undefined` | Nếu có: `effectiveToYear >= effectiveFromYear` | `DATA-REF` — `holiday-rules.json` |
| `sourceIds` | `string[]` | `minItems: 1`, `^src-[a-z0-9-]+$` | `Yes` | `["src-vn-labor-code-2019"]` | Mọi ID phải tồn tại và `published` trong `sources.json` | `DATA-REF` — `sources.json` |
| `status` | `RuleLifecycleStatus` | `"draft" \| "published" \| "retired"` | `Yes` | `"published"` | Chỉ `"published"` được đưa vào `RuleSnapshot` | `DATA-REF` — `holiday-rules.json` |

### 4.4 `HolidayOverride` (`holiday-overrides/<YYYY>.json` — Đã chuẩn hóa mapping `ruleKey`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `id` | `string` | `^[a-z0-9-]+$` | `Yes` | `"ovr-2026-tet-1"` *(trích `S05`)* | Duy nhất trong toàn bộ năm | `DATA-REF` — `holiday-overrides/<YYYY>.json` |
| `overrideKey` | `string` | `^[a-z0-9-]+$` | `Yes` | `"vn-2026-tet-29-chap"` | Duy nhất; làm `HolidayOccurrence.ruleKey` mặc định khi `targetRuleKey` vắng mặt (`D-S07-03`) | `DATA-REF` — `holiday-overrides/<YYYY>.json` |
| `targetYear` | `number` (`integer`) | `minSolarYear .. maxSolarYear` | `Yes` | `2026` | Khớp tên file `<YYYY>.json` và `solarDate.year === targetYear` | `DATA-REF` — `holiday-overrides/<YYYY>.json` |
| `overrideType` | `HolidayOverrideType` | `"add-day-off" \| "replace-rule" \| "cancel" \| "annotate-swap"` | `Yes` | `"add-day-off"` | Tuyệt đối không tự sinh cho năm chưa có công văn (`AC-06`) | `DATA-REF` — `holiday-overrides/<YYYY>.json` |
| `targetRuleKey` | `string` | `^[a-z0-9-]+$` | `Conditional` (Bắt buộc nếu `"replace-rule"` hoặc `"cancel"`; tùy chọn cho `"add-day-off"`/`"annotate-swap"`) | `undefined` (hoặc `"vn-tet-nguyen-dan"`) | Khi có mặt, phải khớp một `HolidayRule.ruleKey` tồn tại; dùng cho dedup/mapping sang `HolidayOccurrence.ruleKey` | `DATA-REF` — `holiday-rules.json` (`S05`/`S07` sync) |
| `title` | `string` | Non-empty tiếng Việt | `Yes` | `"Nghỉ Tết Âm lịch Bính Ngọ (29 tháng Chạp Ất Tỵ)"` | Theo công văn công bố chính thức | `DATA-REF` — `9441/TB-BNV` (`S05`) |
| `solarDate` | `SolarDate` (`CivilDateObject`) | `SolarDate` hợp lệ thuộc `targetYear` | `Yes` | `{ "year": 2026, "month": 2, "day": 16 }` | Validate Gregorian nghiêm ngặt; thuần Civil Date | `DATA-REF` — `9441/TB-BNV` (`S05`) |
| `category` | `HolidayCategory` | `"public-holiday" \| "commemoration" \| "tradition"` | `Yes` | `"public-holiday"` | Thường `"public-holiday"` cho lịch nghỉ Nhà nước | `DATA-REF` — `holiday-overrides/<YYYY>.json` |
| `significance` | `HolidaySignificance` | `"major" \| "standard" \| "monthly-observance"` | `Yes` | `"major"` | Không dùng `"monthly-observance"` cho ngày nghỉ chính thức | `DATA-REF` — `holiday-overrides/<YYYY>.json` |
| `isOfficialDayOff` | `boolean` | `true \| false` | `Yes` | `true` | Nếu `overrideType` là `"cancel"` hoặc `"annotate-swap"` → **bắt buộc `false`** | `DATA-REF` — `holiday-overrides/<YYYY>.json` |
| `appliesTo` | `OfficialDayOffScope` | `"all" \| "public-sector" \| "note-enterprise"` | `Optional` | `"public-sector"` | Tránh hiểu nhầm giữa công chức và doanh nghiệp | `DATA-REF` — `9441/TB-BNV` (`S05`) |
| `announcementRef` | `string` | Non-empty string | `Yes` | `"Thông báo 9441/TB-BNV"` | Số hiệu văn bản Nhà nước bắt buộc (`AC-06`) | `DATA-REF` — `gov-announcement` |
| `sourceIds` | `string[]` | `minItems: 1`, `^src-[a-z0-9-]+$` | `Yes` | `["src-vn-bnv-2026-9441"]` | Phải trỏ tới `RuleSource` có `status === "published"` | `DATA-REF` — `sources.json` |
| `status` | `RuleLifecycleStatus` | `"draft" \| "published" \| "retired"` | `Yes` | `"published"` | Chỉ `"published"` được áp dụng | `DATA-REF` — `holiday-overrides/<YYYY>.json` |

### 4.5 `HolidayOccurrence` (`Occurrence` — Sự kiện đã quy đổi cho một năm dương)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `id` | `string` | Non-empty string | `Yes` | `"occ-2026-vn-2026-tet-29-chap"` *(minh họa)* | Định danh ổn định trong một `rulesVersion` | `DATA-REF` — Engine `holidays.getHolidays` |
| `ruleKey` | `string` | `^[a-z0-9-]+$` | `Yes` | `"vn-2026-tet-29-chap"` | Từ `HolidayRule.ruleKey` hoặc **`override.targetRuleKey ?? override.overrideKey`** (`D-S07-03`); dùng tạo `dedupKey = "${ruleKey}::${Y}-${M}-${D}"` | `DATA-REF` — Engine `holidays` (`S05`/`S07`) |
| `title` | `string` | Non-empty tiếng Việt | `Yes` | `"Nghỉ Tết Âm lịch Bính Ngọ (29 tháng Chạp Ất Tỵ)"` | Kế thừa từ rule hoặc override | `DATA-REF` — `HolidayRule` / `HolidayOverride` |
| `shortNote` | `string` | Chuỗi 1 câu ngắn | `Optional` | `"Ngày Quốc lễ tưởng niệm các Vua Hùng..."` | Không sao chép ngoài | `DATA-REF` — `HolidayRule.shortNote` |
| `solarDate` | `SolarDate` | Trong `[minSolarYear .. maxSolarYear]` | `Yes` | `{ "year": 2026, "month": 2, "day": 16 }` | Quy đổi qua `lunarToSolar` nếu `basis === "lunar"`; thuần Civil Date | `DATA-CORE` + `DATA-REF` — Engine |
| `lunarDate` | `LunarDate` | `LunarDate` hợp lệ | `Yes` | `{ "year": 2025, "month": 12, "day": 29, "isLeapMonth": false }` *(trích `S05`)* | Khớp `solarToLunar(solarDate)` | `DATA-CORE` — Engine `lunar` |
| `category` | `HolidayCategory` | `"public-holiday" \| "commemoration" \| "tradition"` | `Yes` | `"public-holiday"` | Giữ đúng phân nhóm, không nhầm kỷ niệm là ngày nghỉ | `DATA-REF` — `HolidayRule` / `HolidayOverride` |
| `dateBasis` | `HolidayBasis` | `"solar" \| "lunar" \| "official-announcement"` | `Yes` | `"official-announcement"` | `"official-announcement"` khi xuất phát hoặc bị thay thế bởi `HolidayOverride` | `DATA-REF` — Engine `holidays` |
| `significance` | `HolidaySignificance` | `"major" \| "standard" \| "monthly-observance"` | `Yes` | `"major"` | Dùng để lọc cho `YearOverview` và `SCR-06` | `DATA-REF` — `HolidayRule` / `HolidayOverride` |
| `isOfficialDayOff` | `boolean` | `true \| false` | `Yes` | `true` | Chỉ `true` với `public-holiday` trong hiệu lực pháp lý hoặc `add-day-off` có nguồn | `DATA-REF` — `HolidayRule` / `HolidayOverride` |
| `appliesTo` | `OfficialDayOffScope` | `"all" \| "public-sector" \| "note-enterprise"` | `Optional` | `"public-sector"` | Có mặt khi phát sinh từ `HolidayOverride` có phạm vi riêng | `DATA-REF` — `HolidayOverride` |
| `announcementRef` | `string` | Non-empty string | `Optional` | `"Thông báo 9441/TB-BNV"` | Bắt buộc khi `dateBasis === "official-announcement"` | `DATA-REF` — `HolidayOverride` |
| `isLeapMonthOccurrence` | `boolean` | `true \| false` | `Yes` | `false` | Khớp `lunarDate.isLeapMonth` | `DATA-CORE` — Engine `lunar` |
| `sourceIds` | `string[]` | `minItems: 1` | `Yes` | `["src-vn-bnv-2026-9441"]` | Toàn bộ nguồn đã `published` làm căn cứ cho occurrence này | `DATA-REF` — `RuleSource` |
| `rulesVersion` | `string` | Khớp `RuleSnapshot.rulesVersion` | `Yes` | `"vn-cal-2026.1"` *(minh họa)* | Bảo đảm truy vết phiên bản | `DATA-REF` — `RuleSnapshot` |

### 4.6 `RuleSnapshot` (Runtime Immutable Input cho `CalendarEngine`)

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `rulesVersion` | `string` | Khớp `RuleVersion.version` | `Yes` | `"vn-cal-2026.1"` *(minh họa)* | Thuộc bản `RuleVersion` `status === "published"` | `DATA-REF` — `RuleRepository` |
| `supportedSolarRange` | `{ minSolarYear: number; maxSolarYear: number }` | `1900 .. 2100` | `Yes` | `{ "minSolarYear": 1901, "maxSolarYear": 2100 }` | Truyền vào `CalendarConfig` | `DATA-REF` — `RuleVersion` |
| `verifiedSolarRange` | `{ minSolarYear: number; maxSolarYear: number } \| null` | `null` hoặc phạm vi đã pass fixture | `Nullable` (`Yes`) | `null` | Dùng hiển thị minh bạch trên `/gioi-thieu` (`SCR-07`) | `DATA-REF` — `RuleVersion` |
| `sources` | `RuleSource[]` | Chỉ `status === "published"` | `Yes` | `[...]` | Không chứa bản ghi `draft`/`retired` | `DATA-REF` — `FileRuleRepository` |
| `holidayRules` | `HolidayRule[]` | Chỉ `status === "published"` có `sourceIds` hợp lệ | `Yes` | `[...]` | Đã lọc trước khi đưa vào Engine | `DATA-REF` — `FileRuleRepository` |
| `holidayOverrides` | `HolidayOverride[]` | Chỉ `status === "published"` có `sourceIds` hợp lệ | `Yes` | `[...]` | Đã lọc trước khi đưa vào Engine | `DATA-REF` — `FileRuleRepository` |
| `culturalConfig` | `{ canChiEnabled, solarTermEnabled, auspiciousHoursEnabled, sourceIds, conventionId?, midnightConvention? }` | Dẫn xuất từ `CulturalRuleSet` | `Optional` | `{ "canChiEnabled": false, "solarTermEnabled": false, "auspiciousHoursEnabled": false, "sourceIds": [] }` | Nếu vắng mặt hoặc `status !== "published"` → mọi mục `FR-07` trả `"unavailable"` | `DATA-CULT` — `CulturalRuleSet` |

---

## 5. Static File Envelopes (`sources.json`, `holiday-rules.json`, `holiday-overrides/<YYYY>.json`, `cultural-rules.json`)

Mọi file dữ liệu tĩnh trong `versions/<version>/` sử dụng phong bì metadata chung để validate schema và phiên bản trước khi tính checksum:

| Field | Type | Range / Domain | Required | Example | Constraint | Source |
|---|---|---|---|---|---|---|
| `$schema` | `string` | Đường dẫn tương đối tới `../../schemas/*.schema.json` | `Optional` | `"../../schemas/holiday-rules.schema.json"` | Hỗ trợ IDE & JSON Schema validator | `DATA-REF` — Static JSON |
| `rulesVersion` | `string` | Khớp tên thư mục `versions/<version>/` | `Yes` | `"vn-cal-2026.1"` *(minh họa)* | Bắt buộc khớp `RuleVersion.version` trong `manifest.json` | `DATA-REF` — Static JSON |
| `schemaVersion` | `string` | SemVer (`^\d+\.\d+\.\d+$`) | `Yes` | `"1.0.0"` | Khớp `RuleVersion.schemaVersion` | `DATA-REF` — Static JSON |
| `generatedAt` | `string` (`IsoCivilDate`) | `YYYY-MM-DD` | `Yes` | `"2026-12-17"` | Civil Date thuần, không gắn timestamp | `DATA-STATE` — Static JSON |
| `description` | `string` | Chuỗi mô tả ngắn | `Optional` | `"Bộ quy tắc ngày lễ MVP..."` | Dùng gắn nhãn minh họa khi ở `draft` | `DATA-REF` — Static JSON |
| `targetYear` *(chỉ `holiday-overrides/<YYYY>.json`)* | `number` (`integer`) | `1900 .. 2100` | `Conditional` | `2026` | Khớp `<YYYY>` tên file và toàn bộ `overrides[].targetYear` | `DATA-REF` — `holiday-overrides/<YYYY>.json` |
| `sources \| rules \| overrides` | `Array` | Mảng bản ghi tương ứng loại file | `Yes` | `[...]` | Tuân thủ chặt schema từng phần tử ở §4 | `DATA-REF` — Static JSON |

---

## 6. Ma trận Ràng buộc Toàn vẹn Liên thực thể (Cross-Entity Integrity Rules)

| Mã quy tắc | Thực thể liên quan | Quy tắc Bắt buộc | Điểm kiểm tra |
|---|---|---|---|
| **`IR-01`** | `SolarDate`, `LunarDate`, `HolidayOverride`, `MonthCell` | Cấm dùng JS `Date`, Unix epoch milliseconds hoặc chuỗi timestamp để đại diện ngày dân dụng; mọi `month` âm lịch nằm trong `1..12` (cấm `month = 13`). | JSON Schema + TS Strict (`C01`–`C02`, `F03`) |
| **`IR-02`** | `RuleSource` ↔ `HolidayRule` / `HolidayOverride` / `CulturalRuleSet` | Mọi `sourceId` trong bản ghi `status === "published"` bắt buộc tồn tại trong `sources.json` với `status === "published"`. | Validator Bước 3 (`F03`) |
| **`IR-03`** | `HolidayRule` / `HolidayOverride` | Không cho phép `category !== "public-holiday"` mà `isOfficialDayOff === true`; mọi `overrideType ∈ {"cancel", "annotate-swap"}` bắt buộc `isOfficialDayOff === false`. | JSON Schema `allOf` + Validator (`F03`, `C06`) |
| **`IR-04`** | `HolidayOverride` → `HolidayOccurrence` | `occurrence.ruleKey = override.targetRuleKey ?? override.overrideKey`; khóa dedup `"${ruleKey}::${Y}-${M}-${D}"` **không** được xóa 2 sự kiện khác `ruleKey` rơi vào cùng một `SolarDate`. | Engine `holidays` (`C06`) |
| **`IR-05`** | `CulturalRuleSet` ↔ `CulturalInfo<T>` | Nếu `status !== "published"` hoặc cờ `enabled === false` hoặc `sourceIds` rỗng/không `published` → trả `{ status: "unavailable", reason }`, không làm hỏng `DayInfo.solar`/`lunar`/`weekday`. | Engine `can-chi`/`solar-terms`/`culture` (`C07`–`C10`, `TC-012`) |
| **`IR-06`** | `ReleaseManifest` ↔ `versions/<version>/*` | `manifest.activeVersion` trên môi trường production chỉ được trỏ tới `RuleVersion` có `status === "published"` và khớp 100% SHA-256 `files` & `checksum`. | `FileRuleRepository` boot check (`F03`, `S08`) |
| **`IR-07`** | `MonthCell` ↔ `CalendarConfig` | Ô tháng liền kề có `solar.year < minSolarYear \|\| solar.year > maxSolarYear` bắt buộc có `lunar = null`, `isInSupportedRange = false`, `isBoundaryDisabled = true`, `holidays = []`. | Engine `month` (`C11`, `AC-03.2`) |
