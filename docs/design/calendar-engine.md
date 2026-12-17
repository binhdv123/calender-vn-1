# Đặc tả Kỹ thuật Calendar Engine — Lịch Việt

- **Task ID:** `S03`
- **Ngày lập:** `2026-12-17`
- **Trạng thái:** **`Proposed` (Chờ Reviewer Agent kiểm tra độc lập và Chủ dự án phê duyệt tại `S15` / `G02`)**
- **Phạm vi Phase:** Design Phase trước `G02` — tài liệu này đặc tả kiến trúc nội bộ, hợp đồng TypeScript và quy tắc vận hành của `packages/calendar-engine`; **không** scaffold source code hay tạo database trước Design Gate `G02`.
- **Tài liệu tham chiếu:**
  - [MASTER_DESIGN.md](../MASTER_DESIGN.md) (v1.2, §4–§5, §15)
  - [00-product-brief.md](../00-product-brief.md) (`A01` — `DONE`)
  - [traceability.md](../requirements/traceability.md) (`A03` — `DONE`)
  - [ADR-001-002-016.md](../adr/ADR-001-002-016.md) (`A04` — `DONE`)
  - [lunar-calendar-sources.md](../research/lunar-calendar-sources.md) (`S01` — `DONE`)
  - [ADR-005-006-007.md](../adr/ADR-005-006-007.md) & [03-calendar-rules.md](../03-calendar-rules.md) (`S02` — `DONE`)
  - [fixture-manifest.md](../research/fixture-manifest.md) *(đồng đầu ra của `S03`)*

---

## 1. Mục tiêu, Ranh giới Kiến trúc & Nguyên tắc Bất biến

### 1.1 Mục tiêu của `packages/calendar-engine`
`packages/calendar-engine` là **nguồn tính toán lịch duy nhất** (*Single Source of Calendar Truth*) của hệ thống Lịch Việt, dùng chung cho Next.js Server Components, Route Handlers (`/api/v1/calendar/*`) và bộ kiểm thử tự động (`C01`–`C12`, `Q01`).

### 1.2 Nguyên tắc Bất biến (Hard Constraints)
1. **Pure TypeScript & Strict Mode:** Biên dịch với `tsconfig` strict (`strict: true`, `noUncheckedIndexedAccess: true`, `exactOptionalPropertyTypes: true`). Không sử dụng `any` không kiểm soát.
2. **Độc lập hoàn toàn với Framework, DB & Network:**
   - **Cấm import:** `react`, `react-dom`, `next/*`, `@prisma/client`, `mysql2`, `node:http`, `node:https`, `fetch`, DOM/Browser APIs (`window`, `document`, `localStorage`).
   - **Cấm đọc đồng hồ/múi giờ hệ thống:** Không gọi `Date.now()`, `new Date()`, `Intl.DateTimeFormat().resolvedOptions()`, hoặc đọc `process.env.TZ` trong bất kỳ hàm nào của engine.
3. **Thuần Ngày Dân dụng (Civil Date Only):** Không dùng Unix timestamp làm đơn vị đại diện ngày lịch dương/âm. Mọi phép tính số học ngày thực hiện bằng **Julian Day Number (JDN)** số nguyên thuần túy.
4. **Tháng nhuận Âm lịch Tường minh:** Mọi ngày âm lịch bắt buộc có cấu trúc `{ year, month, day, isLeapMonth: boolean }`. **Cấm tuyệt đối** dùng `month = 13` hoặc chuỗi thiếu cấu trúc để đại diện tháng nhuận.
5. **Không Silent Normalization:** Input ngày sai định dạng hoặc không tồn tại (như `2026-02-31`, `1900-02-29`, ngày `30` ở tháng âm 29 ngày, `isLeapMonth: true` ở tháng không nhuận) phải trả `Result` lỗi tường minh, **không** tự nắn sang ngày/tháng khác.
6. **Phân tách `DATA-CORE`, `DATA-REF` và `DATA-CULT` (`ADR-016`):**
   - `FR-07` (`canChi`, `solarTerm`, `auspiciousHours`) trả kết quả bọc trong `CulturalInfo<T>`.
   - Khi một thành phần `FR-07` chưa đạt Gate nguồn dữ liệu & fixture (`S04`/`G02`/`C07`–`C09`), thành phần đó trả `{ status: "unavailable", reason }`, **tuyệt đối không** làm lỗi `getDayInfo` hay làm hỏng dữ liệu `DATA-CORE` (`solar`, `lunar`, `weekday`).
7. **Không Tự ý Tuyên bố Đã Kiểm chứng:** Mọi phạm vi năm (`1901–2100` Phương án A hoặc `1900–2100` Phương án B) trong tài liệu này đều là **đề xuất thiết kế** từ `S02`; `verifiedSolarRange` chỉ được điền sau khi pass 100% kiểm chứng độc lập 3 lớp ở `C03`–`C05` & `Q01`.

---

## 2. Phân tách Module Nội bộ & Đồ thị Phụ thuộc

### 2.1 Cấu trúc thư mục mục tiêu (`packages/calendar-engine/`)
*(Chỉ triển khai code sau khi Design Gate `G02` được phê duyệt và Foundation `F01`–`F03` hoàn tất.)*

```text
packages/calendar-engine/
├── src/
│   ├── domain/        # Value objects, CalendarConfig, Result<T>, Errors, CulturalInfo<T>, Provenance
│   ├── solar/         # Gregorian validation, leap year, JDN civil math, weekday, addSolarDays
│   ├── astronomy/     # AstronomyProvider port + adapter (4B: astronomy-engine MIT / 4A: Meeus)
│   ├── lunar/         # LunarYearStructure, tháng 11 Đông chí, isLeapMonth, solarToLunar, lunarToSolar, monthOptions
│   ├── holidays/      # Rule evaluation (solar/lunar/override), leapMonthPolicy, sort/dedup
│   ├── can-chi/       # [FR-07 Gate — chi tiết chốt tại S04] Can Chi năm/tháng/ngày
│   ├── solar-terms/   # [FR-07 Gate — chi tiết chốt tại S04] 24 Tiết khí & thời điểm UTC+7
│   ├── culture/       # [FR-07 Gate — chi tiết chốt tại S04] 12 Giờ Hoàng đạo/Hắc đạo
│   ├── day/           # DayInfo aggregate + formatters
│   ├── month/         # MonthGrid 7 cột (weekStartsOn = 1) + adjacent cells + boundary flags
│   ├── year/          # YearOverview 12 mini-months (chỉ tính dữ liệu tối thiểu, zero N+1)
│   └── index.ts       # Public API exports + version metadata
└── tests/
    ├── fixtures/      # Golden fixtures độc lập & fixture manifest (C03)
    ├── unit/          # domain, solar, astronomy, lunar, holidays, can-chi, solar-terms, culture
    ├── integration/   # day, month, year aggregates, provenance & unavailable contract
    └── property/      # Exhaustive round-trip, monotonicity, invariants (C04/C05)
```

### 2.2 Trách nhiệm & Đồ thị Phụ thuộc (DAG — Không vòng phụ thuộc)

```mermaid
flowchart BT
  DOM["domain (types, config, errors, result)"]
  SOL["solar (Gregorian, JDN, weekday)"]
  AST["astronomy (AstronomyProvider port + 4B/4A adapter)"]
  LUN["lunar (LunarYearStructure, conversions, monthOptions)"]
  HOL["holidays (rules, overrides, leapMonthPolicy)"]
  CAN["can-chi (FR-07 Gate)"]
  TRM["solar-terms (FR-07 Gate)"]
  CUL["culture / auspiciousHours (FR-07 Gate)"]
  DAY["day (DayInfo aggregate)"]
  MON["month (MonthGrid aggregate)"]
  YEA["year (YearOverview aggregate)"]

  SOL --> DOM
  AST --> DOM
  AST --> SOL
  LUN --> DOM
  LUN --> SOL
  LUN --> AST
  HOL --> DOM
  HOL --> SOL
  HOL --> LUN
  CAN --> DOM
  CAN --> SOL
  CAN --> LUN
  TRM --> DOM
  TRM --> SOL
  TRM --> AST
  CUL --> DOM
  CUL --> CAN
  DAY --> DOM
  DAY --> SOL
  DAY --> LUN
  DAY --> HOL
  DAY --> CAN
  DAY --> TRM
  DAY --> CUL
  MON --> DOM
  MON --> SOL
  MON --> LUN
  MON --> HOL
  YEA --> DOM
  YEA --> SOL
  YEA --> HOL
```

### 2.3 Bảng Tách Biệt Trách nhiệm Từng Module

| Module | Trách nhiệm chính | Không làm | Task triển khai sau `G02` |
|---|---|---|---|
| `domain` | Định nghĩa kiểu bất biến (`SolarDate`, `LunarDate`, `Result<T>`, `CalendarErrorCode`, `CalendarConfig`, `RuleSnapshot`, `CulturalInfo<T>`) | Không chứa logic tính toán lịch hay I/O | `C01` |
| `solar` | Validate ngày Gregorian nghiêm ngặt, năm nhuận thế kỷ, đổi `SolarDate ↔ JDN`, `weekday` (`1..7`), `addSolarDays`, `compareSolarDates` | Không đụng tới lịch âm hay `Date.now()` | `C02` |
| `astronomy` | Cung cấp port `AstronomyProvider` để tính các điểm Sóc (New Moon) và kinh độ Mặt Trời theo `UT` rồi quy đổi sang mốc `UTC+7` trong vùng đệm `±2` năm | Không tự đánh số tháng âm hay suy luận lịch sử | `C04` (kèm port ở `C01`) |
| `lunar` | Dựng cấu trúc năm âm từ chuỗi Sóc & Đông chí `UTC+7`, xác định tháng nhuận (`isLeapMonth`), cache theo `lunarYear` trong context, `solarToLunar`, `lunarToSolar`, `getLunarMonthOptions` | Không tính Can Chi/Giờ tốt; không tự bỏ qua lỗi biên `OUT_OF_SUPPORTED_RANGE` | `C04`, `C05` |
| `holidays` | Resolve `HolidayRule[]` (`basis: solar/lunar`) và `HolidayOverride[]` (`published` only), áp dụng `leapMonthPolicy`, gộp & sort ổn định | Không đọc file JSON trực tiếp từ disk; không bịa ngày nghỉ bù | `C06` |
| `can-chi`, `solar-terms`, `culture` | Tính Can Chi, tiết khí, 12 giờ hoàng đạo/hắc đạo khi snapshot có rule `verified`; ngược lại trả `{ status: "unavailable", reason }` | Không tự bật khi thiếu `sourceIds` hoặc chưa qua Gate `S04`/`G02` | `C07`, `C08`, `C09` |
| `day` | Tổng hợp `DayInfo` duy nhất cho `SCR-01`/`SCR-02` và formatter tiếng Việt | Không truy vấn DB trực tiếp | `C10` |
| `month`, `year` | Dựng `MonthGrid` (4–6 hàng tuần, `weekStartsOn = 1`, ô lân cận có cờ biên) và `YearOverview` 12 tháng tối thiểu | `getYearOverview` **không** tính `CanChi`/`auspiciousHours` cho từng ngày trong năm (tránh N+1) | `C11` |

---

## 3. Domain Model & Hợp đồng Kiểu Dữ liệu (`TypeScript Strict`)

*(Các định nghĩa TypeScript dưới đây là đặc tả thiết kế hợp đồng của `S03`, kế thừa và chuẩn hóa chi tiết từ `MASTER_DESIGN.md` §5.3.)*

### 3.1 Civil Dates & Configuration

```ts
/** Ngày dương lịch theo chuẩn Gregorian thuần dân dụng (không timestamp, không timezone máy). */
export interface SolarDate {
  readonly year: number;  // Số nguyên; phạm vi công bố theo CalendarConfig [minSolarYear..maxSolarYear]
  readonly month: number; // Số nguyên 1..12
  readonly day: number;   // Số nguyên 1..daysInSolarMonth(year, month)
}

/** Ngày âm lịch Việt Nam; cấm tuyệt đối dùng month = 13 cho tháng nhuận. */
export interface LunarDate {
  readonly year: number;        // Năm âm lịch; có thể = minSolarYear - 1 cho các ngày đầu năm dương
  readonly month: number;       // Số nguyên 1..12
  readonly day: number;         // Số nguyên 1..29 hoặc 1..30 tùy độ dài tháng âm
  readonly isLeapMonth: boolean;
}

/** Thứ trong tuần theo chuẩn ISO / Quyết định A01: Thứ Hai = 1 .. Chủ nhật = 7. */
export type Weekday = 1 | 2 | 3 | 4 | 5 | 6 | 7;

export interface CalendarConfig {
  readonly timezone: "Asia/Ho_Chi_Minh";
  readonly utcOffsetMinutes: 420; // Cố định UTC+7
  readonly weekStartsOn: 1;       // Bắt buộc Thứ Hai (A01)
  readonly minSolarYear: number;  // Đề xuất S02 Phương án A: 1901 (hoặc 1900 nếu chọn B, 1976 nếu C)
  readonly maxSolarYear: number;  // Đề xuất S02: 2100
  readonly astronomicalBufferYears: 2; // Vùng đệm nội bộ [minSolarYear - 2 .. maxSolarYear + 2]
  readonly engineVersion: string; // SemVer của engine package, vd "1.0.0"
  readonly rulesVersion: string;  // Phiên bản bộ quy tắc đang chạy, vd "vn-cal-2026.1"
}
```

### 3.2 Kết quả & Mã lỗi Chuẩn hóa (`Result<T>`)

```ts
export type CalendarErrorCode =
  | "INVALID_DATE"            // Sai kiểu số nguyên, NaN, tháng ngoài 1..12, ngày không tồn tại trên Gregorian (vd 31/02, 29/02/1900)
  | "OUT_OF_SUPPORTED_RANGE"  // Ngày hợp lệ nhưng ngoài [minSolarYear-01-01 .. maxSolarYear-12-31] (bao gồm lunarToSolar tràn biên)
  | "INVALID_LEAP_MONTH"      // isLeapMonth = true nhưng năm âm đó không có tháng nhuận ở số tháng đã chọn
  | "INVALID_LUNAR_DAY"       // Ngày âm ngoài 1..29/30 (vd ngày 30 ở tháng thiếu 29 ngày)
  | "DATA_UNAVAILABLE";       // Thiếu RuleSnapshot / quy tắc chưa publish / nguồn thiên văn lỗi

export type CalendarInputField = "year" | "month" | "day" | "isLeapMonth" | "date" | "range";

export interface CalendarError {
  readonly ok: false;
  readonly code: CalendarErrorCode;
  readonly message: string;               // Thông điệp tiếng Việt an toàn, không chứa stack trace
  readonly field?: CalendarInputField;    // Gợi ý field cho UI SCR-05 (S11 map sang fields)
  readonly details?: Readonly<Record<string, string | number | boolean>>;
}

export type Result<T> =
  | { readonly ok: true; readonly data: T }
  | CalendarError;
```

**Bảng ánh xạ lỗi nội bộ sang tầng Web/API (liên kết `S11` & `S12`):**

| `CalendarErrorCode` | Nguyên nhân kích hoạt | Hành vi ở Converter (`SCR-05` / `/api/v1/convert/*`) | Hành vi ở Route ngày/tháng/năm (`SCR-02`–`04`) |
|---|---|---|---|
| `INVALID_DATE` | Ngày dương sai cấu trúc, `NaN`, không nguyên, ngày `29/02` năm không nhuận (`1900`, `2100`, `2025`), `31/02`, tháng `0`/`13` | HTTP `422`, gắn lỗi vào `field` tương ứng | HTTP `404` (trang lỗi có hướng dẫn hồi phục `SCR-07`) |
| `OUT_OF_SUPPORTED_RANGE` | Ngày dương ngoài `[minSolarYear-01-01 .. maxSolarYear-12-31]` hoặc `lunarToSolar` ra ngày ở `minSolarYear - 1` / `maxSolarYear + 1` | HTTP `422`, hiển thị rõ dải hỗ trợ `[minSolarYear..maxSolarYear]` | Trang trạng thái Out-of-Range (`404` hoặc `422` tùy route policy chốt tại `S12`) |
| `INVALID_LEAP_MONTH` | Chọn `isLeapMonth: true` cho tháng không có nhuận trong năm âm đó | HTTP `422`, `field: "isLeapMonth"` | Không áp dụng (route URL dùng dương lịch) |
| `INVALID_LUNAR_DAY` | `day < 1`, `day > 30`, hoặc `day === 30` trong tháng âm chỉ có `29` ngày | HTTP `422`, `field: "day"` | Không áp dụng |
| `DATA_UNAVAILABLE` | Lỗi thiếu `RuleSnapshot` published hoặc provider thiên văn không sẵn sàng | HTTP `503`, fallback an toàn (không bịa ngày) | HTTP `503` fallback (riêng `FR-07` trả `CulturalInfo.status = "unavailable"`, **không** ném `DATA_UNAVAILABLE` cho cả ngày) |

### 3.3 Model Tháng âm & Tùy chọn Chuyển đổi (`LunarMonthOption`)

```ts
export type RangeCoverage = "full-in-range" | "partial-in-range" | "out-of-range";

export interface LunarMonthOption {
  readonly lunarYear: number;
  readonly month: number;            // 1..12
  readonly isLeapMonth: boolean;
  readonly daysInMonth: 29 | 30;
  readonly label: string;            // Vd: "Tháng 6" hoặc "Tháng 6 nhuận"
  readonly solarStart: SolarDate;    // Ngày dương tương ứng mùng 1
  readonly solarEnd: SolarDate;      // Ngày dương tương ứng ngày cuối tháng (29 hoặc 30)
  readonly rangeCoverage: RangeCoverage;
}
```
- **Ý nghĩa của `rangeCoverage`:** Khi người dùng mở `SCR-05` và chọn năm âm `minSolarYear - 1` (vd `1900` nếu dải dương là `1901–2100`) hoặc `maxSolarYear` (`2100`), các tháng đầu năm `minSolarYear - 1` hoàn toàn nằm ngoài biên dương sẽ mang `out-of-range`, tháng giao năm mang `partial-in-range`, giúp UI giải thích rõ trước khi submit hoặc sau khi `lunarToSolar` trả `OUT_OF_SUPPORTED_RANGE`.

### 3.4 Provenance, `RuleSnapshot`, `HolidayRule` & `CulturalInfo<T>`

```ts
export type RuleLifecycleStatus = "draft" | "published" | "retired";

export interface RuleSource {
  readonly id: string;
  readonly title: string;
  readonly version: string;
  readonly license: string;
  readonly reference?: string;
  readonly reviewedAt?: string; // ISO date YYYY-MM-DD
}

export type CulturalInfo<T> =
  | {
      readonly status: "verified";
      readonly value: T;
      readonly sourceIds: readonly string[];
      readonly rulesVersion: string;
    }
  | {
      readonly status: "unavailable";
      readonly reason: string;
    };

export interface CanChi {
  readonly year: string;
  readonly month: string;
  readonly day: string;
  readonly conventionId: string; // Chốt tại S04 (vd: cách đổi năm/tháng theo Tết vs Lập xuân)
}

export interface SolarTermInfo {
  readonly name: string;          // Tên tiếng Việt chuẩn hóa tại S04
  readonly transitionAt?: string; // ISO-8601 có offset +07:00 nếu ngày này có chuyển tiết khí
  readonly isTransitionDay: boolean;
}

export interface HourRange {
  readonly startMinute: number;        // 0..1439 tính từ 00:00 ngày dân dụng đang xét
  readonly endMinuteExclusive: number; // 1..1440 (nếu giờ Tý cắt qua nửa đêm, model segment sẽ chốt tại S04)
  readonly chiName: string;            // Tý, Sửu, ...
  readonly label: string;              // Vd: "Tý (23:00–24:00)"
  readonly type: "good" | "other";     // Dân gian: Hoàng đạo ("good") vs Hắc đạo ("other")
}

export type HolidayCategory = "public-holiday" | "commemoration" | "tradition";
export type HolidayBasis = "solar" | "lunar" | "official-announcement";
export type LeapMonthPolicy = "regular-only" | "leap-only" | "both";

export interface HolidayRule {
  readonly id: string;
  readonly title: string;
  readonly basis: "solar" | "lunar";
  readonly month: number; // 1..12
  readonly day: number;   // 1..31 (solar) hoặc 1..30 (lunar)
  readonly category: HolidayCategory;
  readonly leapMonthPolicy: LeapMonthPolicy; // Mặc định "regular-only" cho lễ âm
  readonly sourceIds: readonly string[];
  readonly status: RuleLifecycleStatus;      // Engine chỉ tiêu thụ "published"
}

export interface HolidayOverride {
  readonly id: string;
  readonly ruleKey?: string;
  readonly title: string;
  readonly solarDate: SolarDate;
  readonly category: HolidayCategory;
  readonly sourceIds: readonly string[];
  readonly status: RuleLifecycleStatus;      // Chỉ "published"
}

export interface HolidayOccurrence {
  readonly id: string;
  readonly title: string;
  readonly solarDate: SolarDate;
  readonly lunarDate: LunarDate;
  readonly category: HolidayCategory;
  readonly dateBasis: HolidayBasis;
  readonly isOfficialDayOff: boolean; // Chỉ true khi có nguồn pháp lý công bố rõ ràng (S05)
  readonly sourceIds: readonly string[];
}
```

### 3.5 Aggregate DTOs (`DayInfo`, `MonthGrid`, `YearOverview`)

```ts
export interface DayInfo {
  readonly solar: SolarDate;
  readonly lunar: LunarDate;
  readonly weekday: Weekday;
  readonly isToday?: boolean; // Không tự gán trong Engine thuần; tầng Application Service gắn từ Clock Adapter nếu cần
  readonly canChi: CulturalInfo<CanChi>;
  readonly solarTerm: CulturalInfo<SolarTermInfo>;
  readonly auspiciousHours: CulturalInfo<readonly HourRange[]>;
  readonly holidays: readonly HolidayOccurrence[];
  readonly rulesVersion: string;
}

export interface MonthCell {
  readonly solar: SolarDate;
  readonly lunar: LunarDate | null; // null nếu ô thuộc tháng liền kề vượt ngoài [minSolarYear..maxSolarYear]
  readonly weekday: Weekday;
  readonly isCurrentMonth: boolean;
  readonly isInSupportedRange: boolean;
  readonly isBoundaryDisabled: boolean; // true nếu ô tháng liền kề rơi ngoài biên hỗ trợ
  readonly holidays: readonly HolidayOccurrence[];
  readonly hasHoliday: boolean;
}

export interface MonthGrid {
  readonly year: number;
  readonly month: number; // 1..12
  readonly weekStartsOn: 1;
  readonly weeks: readonly (readonly MonthCell[])[]; // Mỗi tuần đúng 7 ô, tổng 4..6 tuần
  readonly rulesVersion: string;
}

export interface YearMonthSummary {
  readonly month: number; // 1..12
  readonly firstWeekday: Weekday;
  readonly daysInMonth: 28 | 29 | 30 | 31;
  readonly holidayDates: readonly SolarDate[]; // Mốc ngày dương có lễ chính trong tháng
}

export interface YearOverview {
  readonly year: number;
  readonly isSolarLeapYear: boolean;
  readonly months: readonly YearMonthSummary[]; // Đúng 12 phần tử theo thứ tự 1..12
  readonly majorHolidays: readonly HolidayOccurrence[];
  readonly rulesVersion: string;
}
```

---

## 4. Thuật toán Lõi, Astronomy Port & Quy tắc Biên

### 4.1 Số học Ngày Dân dụng (Gregorian Civil Date & JDN)
1. **Julian Day Number (JDN) cho Civil Date:**
   - Sử dụng thuật toán số nguyên Gregorian chuẩn (Fliegel–Van Flandern hoặc thuật toán tương đương được chứng minh đẳng trị cho mọi ngày Gregorian):
     - `solarToJdn(y, m, d)`: chuyển bộ ba nguyên `(year, month, day)` thành số nguyên JDN tại chính ngọ (số nguyên thuần, không phần thập phân).
     - `jdnToSolar(jdn)`: chuyển ngược từ số nguyên JDN về `{ year, month, day }`.
   - **Thứ trong tuần (`weekday`):**
     - Từ JDN nguyên (vì JDN `0` mod 7 là Thứ Hai): `((jdn % 7) + 7) % 7 + 1` → cho `1 = Thứ Hai`, `2 = Thứ Ba`, ..., `7 = Chủ nhật`. (Phải có unit test xác minh chéo với các mốc đã biết như `2026-12-17 = 4` Thứ Năm, `2000-01-01 = 6` Thứ Bảy).
   - **Cộng/trừ ngày (`addSolarDays`):**
     - Tính `target = jdnToSolar(solarToJdn(date) + offsetDays)` rồi kiểm tra range `[minSolarYear .. maxSolarYear]`. Không dùng mili-giây `86_400_000`.
2. **Validate Gregorian Nghiêm ngặt:**
   - Kiểm tra `Number.isSafeInteger(year) && Number.isSafeInteger(month) && Number.isSafeInteger(day)`.
   - Kiểm tra `month >= 1 && month <= 12`.
   - `daysInSolarMonth(year, month)`: tháng 2 là `29` nếu `(year % 4 === 0 && year % 100 !== 0) || (year % 400 === 0)`, ngược lại `28` (nhờ vậy `1900-02-29` và `2100-02-29` chắc chắn bị từ chối với `INVALID_DATE`).
   - Kiểm tra `day >= 1 && day <= daysInMonth`. Nếu sai, trả `INVALID_DATE`.
   - Chỉ sau khi hợp lệ mới kiểm tra `[minSolarYear .. maxSolarYear]`; nếu ngoài biên trả `OUT_OF_SUPPORTED_RANGE`. *(Thứ tự ưu tiên lỗi: `INVALID_DATE` trước `OUT_OF_SUPPORTED_RANGE` để ngày `1800-02-31` không bị báo nhầm là ngày hợp lệ ngoài phạm vi).*

### 4.2 Port Thiên văn (`AstronomyProvider`) & Adapter (`ADR-007`)

```ts
/** Thời điểm thiên văn tuyệt đối tính bằng Julian Day (UT) hoặc số giây Unix UT thuần (chỉ dùng nội bộ tầng thiên văn). */
export interface AstronomicalInstant {
  readonly jdUt: number; // Julian Date theo Universal Time (UT)
}

export interface SolarTermEvent {
  readonly termIndex: number; // 0..23; 0 = Xuân phân (0°), ..., 18 = Đông chí (270°) theo quy ước kinh độ Mặt Trời
  readonly longitudeDeg: number;
  readonly instant: AstronomicalInstant;
}

export interface AstronomyProvider {
  readonly providerId: string; // Vd: "astronomy-engine-2.1.19" (4B) hoặc "meeus-clean-room" (4A)
  /** Trả danh sách các thời điểm Sóc (pha 0°) theo thứ tự tăng dần trong khoảng [startJdUt, endJdUt]. */
  findNewMoons(startJdUt: number, endJdUt: number): readonly AstronomicalInstant[];
  /** Trả danh sách các thời điểm Mặt Trời đạt bội số 30° (12 Trung khí) hoặc 15° (24 Tiết khí) trong khoảng [startJdUt, endJdUt]. */
  findMajorSolarTerms(startJdUt: number, endJdUt: number): readonly AstronomicalInstant[];
  /** Tính kinh độ hoàng đạo Mặt Trời [0, 360) tại thời điểm instant (dùng cho xác định Đông chí / Trung khí). */
  getSunEclipticLongitude(instant: AstronomicalInstant): number;
}
```

- **Quy đổi `AstronomicalInstant (UT)` sang ngày dân dụng `UTC+7`:**
  - Vì `JD(UT)` có mốc `0.0` tại `12:00 UT`, nên thời điểm nửa đêm `00:00:00 UTC+7` tương ứng `17:00:00 UT` ngày hôm trước.
  - Do đó, `jdnUtc7 = Math.floor(jdUt + 7 / 24 + 0.5)`.
  - Mọi bài toán xác định **ngày Sóc** và **ngày chứa Trung khí / Đông chí** trong tầng `lunar` chỉ sử dụng số nguyên `jdnUtc7` này, đảm bảo độc lập với đồng hồ/timezone của máy chạy.
  - Khoảng cách tới nửa đêm `00:00 UTC+7` (dùng cho công cụ kiểm chứng biên $\Delta T$ ở `C03`) là phân số `(jdUt + 7 / 24 + 0.5) - jdnUtc7`.

### 4.3 Thuật toán Cấu trúc Năm Âm lịch (`LunarYearStructure`) & Tháng Nhuận
1. **Phạm vi vùng đệm (`Astronomical Buffer ±2`):**
   - Để tính chính xác cho bất kỳ ngày dương nào thuộc `[minSolarYear-01-01 .. maxSolarYear-12-31]`, cần xác định được các năm âm `lunarYear ∈ [minSolarYear - 1 .. maxSolarYear]`.
   - Muốn xác định đủ hai kỳ Đông chí kẹp quanh năm âm `minSolarYear - 1` và năm âm `maxSolarYear`, hàm dựng bảng cấu trúc chạy qua dải Đông chí từ năm dương `minSolarYear - 2` đến `maxSolarYear + 1` (nên buffer thiên văn bao phủ `[minSolarYear - 2 .. maxSolarYear + 2]`).
2. **Các bước dựng `LunarYearStructure` giữa hai kỳ Đông chí liên tiếp:**
   - Bước 1: Lấy điểm Đông chí ($\lambda_\odot = 270^\circ$) cuối năm `Y - 1` (`jdnDongChiPrev`) và Đông chí cuối năm `Y` (`jdnDongChiNext`), đều đã quy đổi sang ngày dân dụng `UTC+7`.
   - Bước 2: Tìm chuỗi các ngày Sóc `M_0, M_1, ..., M_k` sao cho tháng `i` bắt đầu tại ngày Sóc `M_i` (bao gồm `M_i`) và kết thúc trước `M_{i+1}`. Tháng `M_0` là tháng chứa `jdnDongChiPrev` (tháng 11 năm âm `Y - 1`); tháng `M_k` là tháng chứa `jdnDongChiNext` (tháng 11 năm âm `Y`).
   - Bước 3: Số tháng nằm giữa hai kỳ Đông chí là `k`:
     - Nếu `k === 12`: Không có tháng nhuận trong chu kỳ Đông chí này; gán tuần tự `11, 12, 1, 2, ..., 10` với `isLeapMonth = false`.
     - Nếu `k === 13`: Có **1 tháng nhuận** trong chu kỳ Đông chí này (`M_1 .. M_{12}`). Duyệt `i` từ `1` đến `12`: tháng **đầu tiên** mà trong khoảng `[M_i, M_{i+1} - 1]` (theo ngày dân dụng `UTC+7`) **không chứa bất kỳ thời điểm Trung khí nào** (kinh độ Mặt Trời bội số `30°`) được gán **`isLeapMonth = true`** và mang cùng số tháng với `M_{i-1}`. Các tháng còn lại gán tuần tự `12, 1, 2, ..., 10` với `isLeapMonth = false`.
   - *(Ghi chú ca biên `2033–2034`)*: Quy tắc "duyệt từ `M_1` sau tháng 11 chứa Đông chí và chọn tháng đầu tiên không có Trung khí" giải quyết chính xác chu kỳ `2033–2034` (nơi tháng 11 năm 2033 nhuận sau khi có hai tháng không chứa Trung khí trong chu kỳ — kiểm chứng bắt buộc tại `C03`).
3. **Cache nội bộ không Hidden Global State:**
   - Tạo `CalendarEngineContext` (chứa `config`, `astronomyProvider`, `rulesSnapshot` và `lunarYearCache: Map<number, LunarYearStructure>` riêng của instance context đó).
   - Không lưu `static/global mutable cache` ngoài context để bảo đảm đổi `config` hoặc `rulesSnapshot` không bao giờ trộn phiên bản dữ liệu.

### 4.4 Quy tắc Xử lý Biên Cho `solarToLunar`, `lunarToSolar`, `getLunarMonthOptions` (`ADR-006`)

| Phép tính | Input được phép | Kiểm tra biên & Kết quả |
|---|---|---|
| `solarToLunar(date)` | `date` hợp lệ trong `[minSolarYear-01-01 .. maxSolarYear-12-31]` | Luôn thành công; các ngày đầu năm `minSolarYear` trước Tết trả về `lunar.year = minSolarYear - 1`. Ngoài range dương → `OUT_OF_SUPPORTED_RANGE`. |
| `lunarToSolar(lunar)` | Bước 1: `lunar.year ∈ [minSolarYear - 1 .. maxSolarYear]`, `month ∈ 1..12`, `day ∈ 1..30` | Nếu `lunar.year` ngoài `[minSolarYear - 1 .. maxSolarYear]` → `OUT_OF_SUPPORTED_RANGE`. Nếu `isLeapMonth === true` nhưng năm `lunar.year` không nhuận tháng `lunar.month` → `INVALID_LEAP_MONTH`. Nếu `day > daysInLunarMonth` → `INVALID_LUNAR_DAY`. Bước 2: Sau khi ra `solarDate`, kiểm tra `solarDate` có nằm trong `[minSolarYear-01-01 .. maxSolarYear-12-31]` không; nếu rơi vào `minSolarYear - 1` hoặc `maxSolarYear + 1` → **`OUT_OF_SUPPORTED_RANGE`** (tuyệt đối không trả ngày dương chưa kiểm chứng). |
| `getLunarMonthOptions(lunarYear)` | `lunarYear ∈ [minSolarYear - 1 .. maxSolarYear]` | Ngoài `[minSolarYear - 1 .. maxSolarYear]` → `OUT_OF_SUPPORTED_RANGE`. Trả mảng `12` hoặc `13` `LunarMonthOption` theo đúng thứ tự thời gian (tháng nhuận đứng ngay sau tháng thường cùng số) kèm `rangeCoverage`. |

---

## 5. Đặc tả API Nội bộ (`Public Exports` của `packages/calendar-engine`)

### 5.1 Mô hình Khởi tạo (`CalendarContext` & Pure Functions)

Để vừa hỗ trợ gọi dạng pure functions dễ test, vừa không lặp tính toán `RuleSnapshot` và bảng tháng âm:

```ts
export interface RuleSnapshot {
  readonly rulesVersion: string;
  readonly sources: readonly RuleSource[];
  readonly holidayRules: readonly HolidayRule[];
  readonly holidayOverrides: readonly HolidayOverride[];
  /** Cho phép null/undefined khi S04 chưa mở khóa; hoặc cấu hình trạng thái từng mục FR-07. */
  readonly culturalConfig?: {
    readonly canChiEnabled: boolean;
    readonly solarTermEnabled: boolean;
    readonly auspiciousHoursEnabled: boolean;
    readonly sourceIds: readonly string[];
    readonly conventionId?: string;
  };
}

export interface CalendarEngineDeps {
  readonly config: CalendarConfig;
  readonly astronomyProvider: AstronomyProvider;
  readonly rules: RuleSnapshot;
}

export interface CalendarEngine {
  readonly config: CalendarConfig;
  readonly rulesVersion: string;
  validateSolarDate(input: SolarDate): Result<SolarDate>;
  validateLunarDate(input: LunarDate): Result<LunarDate>;
  solarToLunar(input: SolarDate): Result<LunarDate>;
  lunarToSolar(input: LunarDate): Result<SolarDate>;
  getLunarMonthOptions(lunarYear: number): Result<readonly LunarMonthOption[]>;
  getDayInfo(input: SolarDate): Result<DayInfo>;
  getMonthGrid(year: number, month: number): Result<MonthGrid>;
  getYearOverview(year: number): Result<YearOverview>;
  getHolidays(solarYear: number): Result<readonly HolidayOccurrence[]>;
}
```

Ngoài `createCalendarEngine(deps): CalendarEngine`, package export thêm các **pure helper functions** không cần `AstronomyProvider`:
- `isSolarLeapYear(year: number): boolean`
- `daysInSolarMonth(year: number, month: number): Result<28 | 29 | 30 | 31>`
- `validateSolarDateRaw(input: SolarDate): Result<SolarDate>` *(chỉ kiểm tra cấu trúc Gregorian, chưa áp range)*
- `validateSolarDateInRange(input: SolarDate, minYear: number, maxYear: number): Result<SolarDate>`
- `getWeekday(date: SolarDate): Result<Weekday>`
- `compareSolarDates(a: SolarDate, b: SolarDate): Result<-1 | 0 | 1>`
- `addSolarDays(date: SolarDate, offsetDays: number, config?: Pick<CalendarConfig, "minSolarYear" | "maxSolarYear">): Result<SolarDate>`
- `formatSolarDateVi(date: SolarDate): Result<string>` *(vd `"17/12/2026"` hoặc dạng đầy đủ `"Ngày 17 tháng 12 năm 2026"`)*
- `formatLunarDateVi(lunar: LunarDate): Result<string>` *(hiển thị tường minh `"nhuận"` khi `isLeapMonth === true`, vd `"Ngày 08 tháng 11 nhuận năm ..."`, không dùng `"tháng 13"`)*

### 5.2 Hợp đồng Chi tiết Từng Phương thức Chính

| Method | Input | Output (`Result<...>`) | Hành vi bắt buộc & Edge cases |
|---|---|---|---|
| `validateSolarDate` | `SolarDate` | `Result<SolarDate>` | Kiểm tra `INVALID_DATE` trước `OUT_OF_SUPPORTED_RANGE`; không silent normalize. |
| `validateLunarDate` | `LunarDate` | `Result<LunarDate>` | Kiểm tra số nguyên, `month ∈ 1..12`, `typeof isLeapMonth === "boolean"`, `lunar.year ∈ [minSolarYear - 1 .. maxSolarYear]`, kiểm tra năm đó có tháng nhuận tương ứng không (`INVALID_LEAP_MONTH`) và `day <= daysInMonth` (`INVALID_LUNAR_DAY`). |
| `solarToLunar` | `SolarDate` | `Result<LunarDate>` | Validate `SolarDate`; tra `jdn` trong cấu trúc tháng âm; đảm bảo `isLeapMonth` chính xác. |
| `lunarToSolar` | `LunarDate` | `Result<SolarDate>` | `validateLunarDate` → tính `solarDate = solarStart + (day - 1)` → kiểm tra `solarDate` thuộc `[minSolarYear-01-01 .. maxSolarYear-12-31]`, nếu không trả `OUT_OF_SUPPORTED_RANGE`. |
| `getLunarMonthOptions` | `lunarYear: number` | `Result<readonly LunarMonthOption[]>` | Kiểm tra `Number.isSafeInteger(lunarYear)` và `[minSolarYear - 1 .. maxSolarYear]`; trả 12 hoặc 13 option kèm `rangeCoverage`. |
| `getDayInfo` | `SolarDate` | `Result<DayInfo>` | Gọi `solarToLunar`, `getWeekday`, lọc `holidays` cho ngày đó, đánh giá `canChi` / `solarTerm` / `auspiciousHours`. Nếu một mục `FR-07` chưa bật hoặc thiếu `sourceIds`, trả `{ status: "unavailable", reason }` cho riêng mục đó. |
| `getMonthGrid` | `year`, `month` | `Result<MonthGrid>` | Validate `(year, month, 1)`. Luôn dựng lưới `weekStartsOn = 1` (Thứ Hai), từ Thứ Hai đầu tuần chứa ngày 1 đến Chủ nhật cuối tuần chứa ngày cuối tháng (`4`, `5` hoặc `6` tuần). Các ô tháng trước/sau nằm trong range có `lunar` đầy đủ và `isBoundaryDisabled = false`; ô ngoài `[minSolarYear..maxSolarYear]` có `lunar = null`, `isInSupportedRange = false`, `isBoundaryDisabled = true`. |
| `getYearOverview` | `year` | `Result<YearOverview>` | Validate `year ∈ [minSolarYear..maxSolarYear]`. Chỉ tính `firstWeekday`, `daysInMonth` và `majorHolidays` cấp năm; **tuyệt đối không** gọi `getDayInfo` 365/366 lần. |
| `getHolidays` | `solarYear` | `Result<readonly HolidayOccurrence[]>` | Chỉ lọc `status === "published"`. Quy đổi lễ `basis === "lunar"` sang `SolarDate` trong năm dương `solarYear` (chú ý lễ cuối năm âm như 23 tháng Chạp / Tết rơi đầu năm dương kế tiếp → phải xét cả `lunarYear = solarYear - 1` và `solarYear`). Loại trùng/dedup theo `(id, solarDate)` nếu cần; sort tăng dần theo `solarDate` → `categoryPriority` (`public-holiday` < `commemoration` < `tradition`) → `id`. |

---

## 6. Version Quy tắc, Provenance & Quy trình Mở khóa `FR-07`

1. **Quy ước Versioning:**
   - `engineVersion` (SemVer): thay đổi khi sửa code/thuật toán trong `packages/calendar-engine`.
   - `rulesVersion` (`<scope>-<YYYY>.<minor>[-draft]`): gắn với `RuleSnapshot` (dữ liệu lễ, overrides, bảng quy tắc `FR-07`, danh sách `RuleSource`).
   - Mọi `DayInfo`, `MonthGrid`, `YearOverview` trả về đều đính kèm `rulesVersion` để tầng Next.js cache và `/api/v1` meta sử dụng nhất quán (`S13`).
2. **Mặc định An toàn cho `FR-07` (`ADR-016`):**
   - Trước khi `S04` (`cultural-rules.md`, `ADR-008`), `C07`–`C09` và `G02` phê duyệt nguồn + fixture cho từng mảng (`Can Chi`, `Tiết khí`, `12 Giờ Hoàng đạo`), `culturalConfig` mặc định đặt `canChiEnabled: false`, `solarTermEnabled: false`, `auspiciousHoursEnabled: false`.
   - Engine mặc định trả `status: "unavailable"` kèm lý do rõ ràng, không tạo dữ liệu giả.
3. **Quy trình Sửa lỗi Dữ liệu Lịch (`ADR-016` §3):**
   - Phát hiện sai lệch → bổ sung regression fixture có `sourceIds` → sửa logic/snapshot → tăng `engineVersion` hoặc `rulesVersion` → chạy pass 100% test suite + đối chiếu 3 lớp → invalidate cache gắn `rulesVersion` cũ (`S13`).

---

## 7. Chiến lược Kiểm thử & Tích hợp Hệ thống

### 7.1 Kim tự tháp Kiểm thử của `packages/calendar-engine`
1. **Unit Tests (`tests/unit/`):**
   - `domain`: `Result` helpers, immutability/validation shape, `CalendarErrorCode`.
   - `solar`: leap year thế kỷ (`1900`, `2000`, `2100`), ngày `28/29/30/31`, `0`/`13`, `NaN`/float, `addSolarDays` qua tháng/năm, `weekday` (`1..7`).
   - `lunar`: logic chọn Đông chí & tháng không Trung khí (`2033–2034`), `isLeapMonth: false` vs `true`, `INVALID_LEAP_MONTH`, `INVALID_LUNAR_DAY`, biên `Solar-Bounded Range`.
   - `holidays`: lễ dương/âm, `leapMonthPolicy` (`regular-only` không lặp vào tháng nhuận), nhiều lễ cùng ngày, lọc bỏ `draft`.
   - `can-chi`, `solar-terms`, `culture`: test chuyển biên + test bắt buộc trạng thái `unavailable` khi chưa mở Gate `FR-07`.
2. **Golden Fixtures Độc lập (`tests/fixtures/`):** Đặc tả chi tiết tại [fixture-manifest.md](../research/fixture-manifest.md).
3. **Exhaustive Property Tests (`tests/property/`):** Chạy trên toàn bộ `~73.049` ngày (`1901–2100`) hoặc `~73.414` ngày (`1900–2100`) (round-trip, monotonicity, month length, grid invariants) — xác nhận tính nhất quán nội bộ, **không** thay thế đối chiếu độc lập NASA/HKO/Lê Thành Lân.
4. **Ngưỡng Coverage & Boundary Audit:**
   - Mục tiêu coverage `≥ 95%` line và branch (chú trọng các ca biên thực tế theo `03-testing-and-security.md`).
   - Kiểm tra tĩnh trong CI (`F02`): cấm import bất hợp pháp vào `packages/calendar-engine`.

---

## 8. Các Quyết định Liên quan Cần Duyệt (`S03` → `S15` / `G02`)

| Mã quyết định | Nội dung | Đề xuất (`Proposed`) | Tác động & Mốc chốt |
|---|---|---|---|
| `D-S02-01` .. `D-S02-05` | Dải năm (`1901–2100` vs `1900–2100`), hồi tố `UTC+7`, `Solar-Bounded Range ±2`, nhân `astronomy-engine` (`MIT`), Clock Adapter | Kế thừa nguyên trạng từ `ADR-005-006-007` | Chốt tại `S15` / `G02`; khóa `verifiedSolarRange` sau `C03`–`C05` & `Q01` |
| `D-S03-01` (`ADR-004`) | **Mô hình API Engine:** `createCalendarEngine(deps)` (inject `config`, `astronomyProvider`, `RuleSnapshot`) kết hợp pure stateless solar/formatter helpers | Tránh hidden global state, dễ test multi-version và mock `AstronomyProvider` | Rà soát tiếp tại `S06`, `S11`, chốt ở `S15` |
| `D-S03-02` | **Thứ tự ưu tiên validate lỗi:** Kiểm tra `INVALID_DATE` (cấu trúc Gregorian) trước `OUT_OF_SUPPORTED_RANGE` (phạm vi năm) | Tránh báo sai phạm vi cho ngày vô nghĩa như `1800-02-31` | Chốt tại `S11`, `S15` |
| `D-S03-03` | **Sẵn sàng cho `S04` & `S05`:** Mọi quy ước chi tiết `CanChi`, `SolarTerm`, `HourRange` và `HolidayRule` tách riêng sang `S04`/`S05`, Engine dùng `CulturalInfo<T>` với fallback `unavailable` | Tuân thủ `ADR-016` (`Accepted` tại `A04`) | `S04`, `S05`, `G02` |
