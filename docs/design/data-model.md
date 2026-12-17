# Đặc tả Data Model MVP (Không cần DB) — Lịch Việt

- **Task ID:** `S07`
- **Ngày lập:** `2026-12-17`
- **Trạng thái:** **`Proposed` (Chờ Reviewer Agent kiểm tra độc lập và Chủ dự án phê duyệt tại `S08` / `S15` / `G02`)**
- **Phạm vi Phase:** Design Phase trước `G02` — đặc tả mô hình dữ liệu khái niệm (conceptual model), hợp đồng tách biệt *civil date* vs *timestamp*, đồng bộ hóa kiểu dữ liệu giữa `S03`–`S06`, và kiến trúc **file dữ liệu tĩnh versioned kèm provenance** cho MVP không cần DB; **không** scaffold code hay tạo database thật trước `G02`.
- **Tài liệu tham chiếu:**
  - [MASTER_DESIGN.md](../MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL, §3, §5.3, §5.5–§5.6, §7.2–§7.3)
  - [00-product-brief.md](../00-product-brief.md) (`A01` — `DONE`)
  - [traceability.md](../requirements/traceability.md) (`A03` — `DONE`, phân loại `DATA-CORE` / `DATA-REF` / `DATA-CULT` / `DATA-STATE`)
  - [ADR-001-002-016.md](../adr/ADR-001-002-016.md) (`A04` — `DONE`)
  - [03-calendar-rules.md](../03-calendar-rules.md) & [ADR-005-006-007.md](../adr/ADR-005-006-007.md) (`S02` — `DONE`)
  - [calendar-engine.md](./calendar-engine.md) (`S03` — `DONE`)
  - [cultural-rules.md](./cultural-rules.md) & [ADR-008.md](../adr/ADR-008.md) (`S04` — `DONE`)
  - [holiday-rules.md](./holiday-rules.md) & [ADR-014.md](../adr/ADR-014.md) (`S05` — `DONE`)
  - [01-system-design.md](../01-system-design.md) & [ADR-003-004.md](../adr/ADR-003-004.md) (`S06` — `DONE`)
  - [data-dictionary.md](./data-dictionary.md) *(đồng đầu ra của `S07`)*

---

## 1. Mục tiêu, Phạm vi MVP Không cần DB & Nguyên tắc Bất biến

### 1.1 Vai trò của Mô hình Dữ liệu Không cần DB trong Lộ trình `S07` → `S08` → `S10`
Theo [PLAN TASK.md §3](../PLAN%20TASK.md) và [01-system-design.md §2.3](../01-system-design.md):
1. **Mục tiêu `S07`:** Thiết kế mô hình dữ liệu đầy đủ cho toàn bộ MVP dựa trên **tệp tĩnh được kiểm soát phiên bản trong repository** (*source-controlled versioned JSON files + JSON Schemas + SHA-256 manifest*), hoạt động hoàn chỉnh **không cần chạy cơ sở dữ liệu** (`RuleRepository` port nạp `RuleSnapshot` bất biến từ tệp tĩnh đã kiểm chứng).
2. **Làm nền cho quyết định `S08` (`ADR-DB-001`):** Mô hình này vừa là phương án vận hành hợp lệ nếu Chủ dự án chọn MVP *stateless file-based*, vừa đóng vai trò **đầu vào chuẩn hóa (Canonical Import/Seed Source)** nếu `S08`–`S10` chốt dùng MySQL + Prisma để quản trị `rule_versions`, `holiday_rules`, `holiday_overrides` và `active_rule_version` ở runtime.
3. **Không lưu mọi ngày lịch:** Dù dùng file tĩnh hay DB, hệ thống **tuyệt đối không** lưu bảng 73.000+ dòng ngày dương–âm. Toàn bộ `SolarDate`, `LunarDate`, `DayInfo`, `MonthGrid`, `YearOverview` được tính deterministic theo yêu cầu bởi `packages/calendar-engine`.

### 1.2 Nguyên tắc Bất biến (Hard Constraints)
1. **Phân loại 4 tầng dữ liệu (`traceability.md` §2):**
   - `DATA-CORE`: `SolarDate`, `LunarDate`, `Weekday`, `LunarMonthOption`, `MonthGrid`, `YearOverview`, `DayInfo` (lõi dương/âm/thứ).
   - `DATA-REF`: `RuleVersion`, `RuleSource`, `HolidayRule`, `HolidayOverride`, `HolidayOccurrence`, `RuleSnapshot`.
   - `DATA-CULT`: `CulturalInfo<T>`, `CanChi`, `SolarTermInfo`, `HourRange`, `CulturalRuleSet` (`FR-07`, `P0*` có điều kiện).
   - `DATA-STATE`: `CalendarConfig`, `Result<T>`, `CalendarError`, clock `Asia/Ho_Chi_Minh`.
2. **Không trộn Civil Date và Timestamp (`AC 2`):** Mọi ngày lịch dương/âm chỉ biểu diễn bằng cấu trúc ngày dân dụng thuần túy hoặc chuỗi `"YYYY-MM-DD"`; không dùng Unix timestamp, JS `Date`, hoặc millisecond offset trong domain model lịch.
3. **Tháng nhuận âm lịch tường minh:** Luôn dùng `{ month: 1..12, isLeapMonth: boolean }`; **cấm tuyệt đối `month = 13`**.
4. **Không silent normalization & không bịa dữ liệu:** Ngày không tồn tại (`2026-02-31`, `1900-02-29`, ngày `30` tháng âm thiếu, `isLeapMonth: true` không tồn tại) phải trả `Result` lỗi tường minh. Mọi dữ liệu minh họa trong tài liệu gắn nhãn rõ ràng, không dùng làm fixture kiểm chứng.
5. **Chỉ dữ liệu `published` hợp lệ mới vào runtime:** Bản ghi `draft` hoặc `retired`, hoặc thiếu `sourceIds` `published`, bắt buộc bị loại bỏ trước khi tạo `RuleSnapshot`.

---

## 2. Conceptual Data Model (Mô hình Khái niệm)

### 2.1 Sơ đồ Quan hệ Thực thể Khái niệm

```mermaid
erDiagram
    RELEASE_MANIFEST ||--o{ RULE_VERSION : "indexes"
    RULE_VERSION ||--o{ RULE_SOURCE : "cites_published"
    RULE_VERSION ||--o{ HOLIDAY_RULE : "contains"
    RULE_VERSION ||--o{ HOLIDAY_OVERRIDE : "contains"
    RULE_VERSION ||--|| CULTURAL_RULE_SET : "contains"
    RULE_VERSION ||--|| RULE_SNAPSHOT : "materializes"

    RULE_SOURCE }o--o{ HOLIDAY_RULE : "evidences"
    RULE_SOURCE }o--o{ HOLIDAY_OVERRIDE : "evidences"
    RULE_SOURCE }o--o{ CULTURAL_RULE_SET : "evidences"

    RULE_SNAPSHOT ||--|| CALENDAR_CONFIG : "configured_by"
    CALENDAR_CONFIG ||--o{ DAY_INFO : "bounds"

    DAY_INFO ||--|| SOLAR_DATE : "has_solar"
    DAY_INFO ||--|| LUNAR_DATE : "has_lunar"
    DAY_INFO ||--o{ HOLIDAY_OCCURRENCE : "includes"
    DAY_INFO ||--|| CAN_CHI : "cultural_optional"
    DAY_INFO ||--|| SOLAR_TERM_INFO : "cultural_optional"
    DAY_INFO ||--o{ HOUR_RANGE : "cultural_13_segments"

    MONTH_GRID ||--o{ MONTH_CELL : "contains_28_to_42"
    MONTH_CELL ||--|| SOLAR_DATE : "has_solar"
    MONTH_CELL |o--o| LUNAR_DATE : "has_lunar_or_null"
    MONTH_CELL ||--o{ HOLIDAY_OCCURRENCE : "marks"

    YEAR_OVERVIEW ||--o{ YEAR_MONTH_SUMMARY : "contains_12"
    YEAR_OVERVIEW ||--o{ HOLIDAY_OCCURRENCE : "highlights_major"
    YEAR_MONTH_SUMMARY ||--o{ SOLAR_DATE : "holiday_dates"

    HOLIDAY_RULE ||--o{ HOLIDAY_OCCURRENCE : "evaluates_to"
    HOLIDAY_OVERRIDE ||--o{ HOLIDAY_OCCURRENCE : "modifies_or_adds"
    HOLIDAY_OCCURRENCE ||--|| SOLAR_DATE : "occurs_on"
    HOLIDAY_OCCURRENCE ||--|| LUNAR_DATE : "maps_to"
```

### 2.2 Phân loại Thực thể theo Bản chất Vòng đời & Nơi Lưu trữ

| Nhóm | Thực thể | Bản chất | Persist trong File Tĩnh MVP? | Khả năng Sinh / Vòng đời |
|---|---|---|---|---|
| **Computed Civil Core (`DATA-CORE`)** | `SolarDate`, `LunarDate`, `LunarMonthOption`, `DayInfo`, `MonthGrid`, `MonthCell`, `YearOverview`, `YearMonthSummary` | Giá trị tính toán thuần túy (*Value Objects / Aggregates*) | **Không** (tính on-the-fly bởi Engine) | Deterministic theo `(inputDate, CalendarConfig, RuleSnapshot)` |
| **Runtime Envelope (`DATA-STATE`)** | `CalendarConfig`, `Result<T>`, `CalendarError` | Cấu hình runtime bất biến & hợp đồng lỗi | `CalendarConfig` lấy phần tĩnh từ `RuleVersion` + biến môi trường server | Immutable trong suốt một request |
| **Cultural (`DATA-CULT`)** | `CulturalInfo<T>`, `CanChi`, `SolarTermInfo`, `HourRange` | Đầu ra bọc trạng thái `verified` / `unavailable` (`FR-07`) | **Không** persist đầu ra theo ngày; chỉ persist bảng quy tắc/cờ trong `CulturalRuleSet` | Mặc định `unavailable` trước Gate `S04`/`C07`–`C09`/`G02` |
| **Reference & Provenance (`DATA-REF`)** | `ReleaseManifest`, `RuleVersion`, `RuleSource`, `HolidayRule`, `HolidayOverride`, `CulturalRuleSet` | Dữ liệu nguồn & quy tắc được biên tập, kiểm duyệt | **Có** (JSON files versioned trong repo + SHA-256 checksum) | Lifecycle `draft` → `published` → `retired`; bản `published` **bất biến** |
| **Derived Event (`DATA-REF`)** | `HolidayOccurrence` (`Occurrence`) | Sự kiện ngày lễ đã quy đổi cho một `solarYear` cụ thể | **Không** persist cố định (tính từ `HolidayRule` + `HolidayOverride` + Engine) | Có thể memoize trong context Engine theo `(solarYear, rulesVersion)` |
| **Runtime Aggregate (`DATA-REF`)** | `RuleSnapshot` | Ảnh chụp hợp nhất chỉ gồm các bản ghi `published` của 1 `RuleVersion` | Nạp vào bộ nhớ từ file tĩnh bởi `RuleRepository` | Bất biến trong một request (`zero version mixing`) |

---

## 3. Quy tắc Bất biến: Tách biệt Civil Date và Timestamp (`AC 2`)

Để loại bỏ hoàn toàn lỗi lệch `±1` ngày khi server chạy ở `UTC`, máy developer ở múi giờ khác, hoặc người dùng truy cập từ nước ngoài, mọi trường ngày/thời gian trong hệ thống bắt buộc tuân theo bảng phân tách 3 lớp sau:

| Lớp Thời gian | Kiểu Dữ liệu Hợp đồng | Định dạng / Đơn vị | Các Trường Áp dụng | Quy tắc Bất biến & Cấm kỵ |
|---|---|---|---|---|
| **1. Civil Date Object** *(Ngày dân dụng có cấu trúc)* | `SolarDate` (`{ year, month, day }`)<br>`LunarDate` (`{ year, month, day, isLeapMonth }`) | Số nguyên thuần (`year`, `month`, `day`) không giờ/phút/giây/offset | `DayInfo.solar`, `DayInfo.lunar`, `MonthCell.solar`, `MonthCell.lunar`, `HolidayOccurrence.solarDate`, `HolidayOccurrence.lunarDate`, `HolidayOverride.solarDate`, `LunarMonthOption.solarStart/End`, `SolarTermInfo.startedOn`, `YearMonthSummary.holidayDates` | **Cấm** dùng Unix epoch, `Date` object, hoặc chuỗi có `T00:00:00Z`. Phép cộng/trừ/so sánh ngày dương **bắt buộc** dùng số nguyên JDN. |
| **2. Civil Date ISO String** *(Ngày dân dụng dạng chuỗi)* | `IsoCivilDateString` (`string`) | Pattern cố định `^\d{4}-(0[1-9]\|1[0-2])-(0[1-9]\|[12]\d\|3[01])$` (`YYYY-MM-DD`) | `RuleSource.accessedAt`, `RuleSource.reviewedAt`, `FileHeader.generatedAt` | Không mang thành phần giờ hay `Z`. Chỉ biểu diễn ngày lịch hành chính theo chuẩn lịch Gregorian. |
| **3. Point-in-Time Instant** *(Mốc thời điểm tuyệt đối — Timestamp)* | `VnIsoTimestamp` hoặc `UtcIsoTimestamp` (`string`) | `SolarTermInfo.transitionAt`: `YYYY-MM-DDTHH:mm:ss+07:00`<br>`RuleVersion.publishedAt`: `YYYY-MM-DDTHH:mm:ssZ` | `SolarTermInfo.transitionAt` (thời điểm giao tiết khí ở VN), `RuleVersion.publishedAt` (audit log phát hành phiên bản) | **Cấm** dùng timestamp này để thay thế `SolarDate`/`LunarDate` của `DayInfo` hay khóa tra cứu ngày lễ. `ClockAdapter` là nơi duy nhất chuyển `now` sang `SolarDate` theo `Asia/Ho_Chi_Minh`. |
| **4. Intra-day Civil Minute** *(Phút trong ngày dân dụng)* | `number` (integer) | `0..1439` (`startMinute`), `1..1440` (`endMinuteExclusive`) | `HourRange.startMinute`, `HourRange.endMinuteExclusive` | Tính từ `00:00` ngày dân dụng `UTC+7`. Cấm `endMinuteExclusive > 1440` hoặc dùng epoch milliseconds. |

> **Kiểm tra chéo `AstronomicalInstant` (`jdUt`):** Kiểu `jdUt: number` trong `S03` chỉ tồn tại **nội bộ tầng `astronomy` & `lunar`**, tuyệt đối không xuất hiện trong DTO ra `DayInfo`, API `/api/v1`, hay file JSON tĩnh `DATA-REF`.

---

## 4. Chuẩn hóa & Đồng bộ Hợp đồng TypeScript (`S03` + `S04` + `S05` + `S07`)

Nhằm xử lý triệt để các điểm mở rộng phát sinh từ `S04` (`cultural-rules.md`) và `S05` (`holiday-rules.md`) so với phác thảo ban đầu của `S03` (`calendar-engine.md`), `S07` chuẩn hóa bộ hợp đồng thống nhất dưới đây (làm nguồn duy nhất cho `S08`–`S11` và `C01`–`C12`):

### 4.1 Đồng bộ `DATA-CORE` & `DATA-CULT` (kế thừa `S03` + 4 trường tùy chọn từ `S04`)

```ts
export interface SolarDate {
  readonly year: number;
  readonly month: number; // 1..12
  readonly day: number;   // 1..daysInSolarMonth(year, month)
}

export interface LunarDate {
  readonly year: number;        // Có thể = minSolarYear - 1 ở đầu năm dương
  readonly month: number;       // 1..12 (Cấm month = 13)
  readonly day: number;         // 1..29 hoặc 1..30
  readonly isLeapMonth: boolean;
}

export type Weekday = 1 | 2 | 3 | 4 | 5 | 6 | 7; // Thứ Hai = 1 .. Chủ nhật = 7

export interface SolarTermInfo {
  readonly name: string;               // Tên tiếng Việt chuẩn từ danh mục 24 tiết khí (S04)
  readonly transitionAt?: string;      // ISO-8601 bắt buộc offset +07:00 nếu isTransitionDay === true
  readonly isTransitionDay: boolean;
  readonly previousTermName?: string;  // [Sync S04] Tên tiết khí từ 00:00 đến trước transitionAt trong ngày chuyển tiết
  readonly startedOn?: SolarDate;      // [Sync S04] Ngày dân dụng bắt đầu tiết khí hiện tại (Civil Date thuần, không timestamp)
}

export interface HourRange {
  readonly startMinute: number;        // 0..1439
  readonly endMinuteExclusive: number; // 1..1440
  readonly chiName: string;            // "Tý" .. "Hợi"
  readonly label: string;              // Vd: "Tý (00:00–01:00)"
  readonly type: "good" | "other";     // Hoàng đạo ("good") vs Hắc đạo ("other")
  readonly hourGroupKey?: string;      // [Sync S04] "ty" cho cả 2 segment đầu/cuối ngày; "suu".."hoi" cho các giờ khác
  readonly segmentRole?: "after-midnight" | "before-midnight" | "full"; // [Sync S04]
}
```

### 4.2 Đồng bộ `RuleSource`, `HolidayRule`, `HolidayOverride`, `HolidayOccurrence` & `RuleVersion` (`S03` + `S05` + `S07`)

1. **Hợp nhất `RuleSource` (`S03` + `S05` Minor Sync):**
   - `RuleSource` dùng chung một interface đầy đủ từ file tĩnh đến `RuleSnapshot` (`id`, `sourceKey`, `title`, `publisher`, `sourceType`, `version`, `license`, `reference?`, `accessedAt`, `reviewedAt?`, `reviewedBy?`, `status`).
   - Trường `sourceKey` (kebab-case ASCII duy nhất, khuyến nghị trùng hoặc ánh xạ 1-1 với `id` ở giai đoạn file tĩnh) chuẩn bị sẵn cho khóa duy nhất `rule_sources.source_key` nếu dùng DB ở `S08`–`S10`.
2. **Quy tắc Dẫn xuất `ruleKey` từ `HolidayOverride` sang `HolidayOccurrence` (`S05` Minor Sync):**
   - Ở `S05`, `HolidayOccurrence.ruleKey` là bắt buộc (dùng làm khóa dedup `"${ruleKey}::${Y}-${M}-${D}"`), trong khi `HolidayOverride` loại `"add-day-off"` và `"annotate-swap"` không bắt buộc điền `targetRuleKey`.
   - **Quy tắc chuẩn hóa tại `S07`:**
     - `HolidayOverride` giữ `overrideKey: string` (bắt buộc, duy nhất cho từng override) và `targetRuleKey?: string` (bắt buộc khi `overrideType` là `"replace-rule"` hoặc `"cancel"`, tùy chọn với `"add-day-off"`/`"annotate-swap"`).
     - Khi Engine tạo `HolidayOccurrence` từ một `HolidayOverride` (`add-day-off`, `replace-rule`, `annotate-swap`), giá trị `occurrence.ruleKey` được gán theo công thức xác định:
       `occurrence.ruleKey = override.targetRuleKey ?? override.overrideKey`.
     - Nhờ vậy, mọi `HolidayOccurrence` luôn có `ruleKey` hợp lệ, không rỗng và khóa dedup hoạt động đồng nhất.

```ts
export type RuleLifecycleStatus = "draft" | "published" | "retired";

export type RuleSourceType =
  | "legal-statute"
  | "gov-announcement"
  | "astronomical-ephemeris"
  | "editorial-reference";

export interface RuleSource {
  readonly id: string;                 // Vd: "src-vn-labor-code-2019"
  readonly sourceKey: string;          // Khóa ổn định xuyên suốt các phiên bản / DB future
  readonly title: string;
  readonly publisher: string;
  readonly sourceType: RuleSourceType;
  readonly version: string;            // Số hiệu văn bản hoặc phiên bản nguồn
  readonly license: string;
  readonly reference?: string;         // URL tham chiếu hợp lệ (https://...) hoặc trích dẫn ấn phẩm
  readonly accessedAt: string;         // Civil date ISO "YYYY-MM-DD"
  readonly reviewedAt?: string;        // Civil date ISO "YYYY-MM-DD"
  readonly reviewedBy?: string;
  readonly status: RuleLifecycleStatus;
}

export interface RuleVersion {
  readonly version: string;            // Vd: "vn-cal-2026.1" (format: ^[a-z0-9-]+-\d{4}\.\d+(?:-[a-z0-9.]+)?$)
  readonly schemaVersion: string;      // SemVer của cấu trúc file JSON, vd: "1.0.0"
  readonly engineCompatibility: string; // SemVer range của Calendar Engine, vd: ">=1.0.0 <2.0.0"
  readonly status: RuleLifecycleStatus;
  readonly checksum: string;           // "sha256:<64-hex>" của toàn bộ tập file trong version
  readonly supportedSolarRange: {
    readonly minSolarYear: number;
    readonly maxSolarYear: number;
  };
  readonly verifiedSolarRange: {
    readonly minSolarYear: number;
    readonly maxSolarYear: number;
  } | null;                            // null trước khi pass C03–C05 & Q01
  readonly publishedAt?: string;       // ISO-8601 UTC timestamp "YYYY-MM-DDTHH:mm:ssZ" (chỉ có khi published)
  readonly changelog: string;
  readonly sourceIds: readonly string[];
}

export interface CulturalRuleSet {
  readonly version: string;            // Khớp RuleVersion.version
  readonly status: RuleLifecycleStatus;
  readonly canChi: {
    readonly enabled: boolean;
    readonly conventionId: "vn-canchi-tet-lunar-v1" | "vn-canchi-tietkhi-v1" | null;
    readonly sourceIds: readonly string[];
  };
  readonly solarTerm: {
    readonly enabled: boolean;
    readonly astronomyProviderId: string; // Vd: "astronomy-engine-2.1.19"
    readonly sourceIds: readonly string[];
  };
  readonly auspiciousHours: {
    readonly enabled: boolean;
    readonly midnightConvention: "H1-civil-day" | "H2-next-day-da-ty" | null;
    readonly disclaimer: string;       // Bắt buộc nguyên văn từ S04 / MASTER_DESIGN
    readonly sourceIds: readonly string[];
  };
}
```

---

## 5. Kiến trúc File Dữ liệu Tĩnh, JSON Schema & Provenance (`AC 3`)

### 5.1 Quy ước Vị trí Lưu trữ File Tĩnh (Đồng bộ `S06` & `F03`)
- `01-system-design.md` (`S06`) ghi `apps/web/data/calendar/`, trong khi `PLAN TASK.md` (`F03`) ghi `packages/calendar-engine/src/data/`.
- Để tuân thủ đồng thời quy tắc **Calendar Engine không đọc disk I/O trực tiếp** (`S03` §1.2, §2.3) và **không trùng lặp dữ liệu**:
  - **Đề xuất (`D-S07-01`):** Lưu bộ dữ liệu tĩnh gốc, JSON Schemas và `manifest.json` tại **một vị trí duy nhất** `data/calendar/` ở root workspace (hoặc `apps/web/data/calendar/` nếu đóng gói Docker app riêng lẻ — chốt cuối cùng tại `S08`/`F01`); `packages/calendar-engine` chỉ nhận dữ liệu đã nạp dưới dạng `RuleSnapshot` thuần (hoặc giữ `schema validator` thuần TypeScript không gọi `node:fs`), còn `FileRuleRepository` trong `apps/web/src/server/calendar/` chịu trách nhiệm đọc file, kiểm tra checksum và tạo `RuleSnapshot` bất biến.

### 5.2 Cấu trúc Thư mục File Tĩnh Versioned

```text
data/calendar/
├── manifest.json                         # ReleaseManifest: con trỏ activeVersion + registry các RuleVersion
├── schemas/                              # JSON Schema Draft 2020-12 để validate ở CI & CLI (F03)
│   ├── manifest.schema.json
│   ├── sources.schema.json
│   ├── holiday-rules.schema.json
│   ├── holiday-override.schema.json
│   └── cultural-rules.schema.json
└── versions/
    └── vn-cal-2026.1/                    # Thư mục immutable cho mỗi snapshot version
        ├── sources.json                  # RuleSource[]
        ├── holiday-rules.json            # HolidayRule[]
        ├── cultural-rules.json           # CulturalRuleSet (mặc định FR-07 enabled = false trước Gate)
        └── holiday-overrides/
            └── 2026.json                 # HolidayOverride[] theo từng năm dương đã có công văn
```

### 5.3 Đặc tả JSON Schema (Draft 2020-12) cho Từng Loại File

#### A. `schemas/manifest.schema.json` (Quản lý phiên bản & Checksum)
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://lichviet.local/schemas/manifest.schema.json",
  "title": "Lich Viet Release Manifest",
  "type": "object",
  "additionalProperties": false,
  "required": ["schemaVersion", "activeVersion", "updatedAt", "versions"],
  "properties": {
    "$schema": { "type": "string" },
    "schemaVersion": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$" },
    "activeVersion": {
      "type": "string",
      "pattern": "^[a-z0-9-]+-\\d{4}\\.\\d+(?:-[a-z0-9.]+)?$"
    },
    "updatedAt": { "type": "string", "format": "date-time" },
    "versions": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "version",
          "schemaVersion",
          "engineCompatibility",
          "status",
          "checksum",
          "files",
          "supportedSolarRange",
          "verifiedSolarRange",
          "changelog",
          "sourceIds"
        ],
        "properties": {
          "version": {
            "type": "string",
            "pattern": "^[a-z0-9-]+-\\d{4}\\.\\d+(?:-[a-z0-9.]+)?$"
          },
          "schemaVersion": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$" },
          "engineCompatibility": { "type": "string", "minLength": 1 },
          "status": { "type": "string", "enum": ["draft", "published", "retired"] },
          "checksum": { "type": "string", "pattern": "^sha256:[a-f0-9]{64}$" },
          "files": {
            "type": "object",
            "additionalProperties": { "type": "string", "pattern": "^sha256:[a-f0-9]{64}$" },
            "required": ["sources.json", "holiday-rules.json", "cultural-rules.json"]
          },
          "supportedSolarRange": {
            "type": "object",
            "additionalProperties": false,
            "required": ["minSolarYear", "maxSolarYear"],
            "properties": {
              "minSolarYear": { "type": "integer", "minimum": 1900, "maximum": 2100 },
              "maxSolarYear": { "type": "integer", "minimum": 1900, "maximum": 2100 }
            }
          },
          "verifiedSolarRange": {
            "type": ["object", "null"],
            "additionalProperties": false,
            "required": ["minSolarYear", "maxSolarYear"],
            "properties": {
              "minSolarYear": { "type": "integer", "minimum": 1900, "maximum": 2100 },
              "maxSolarYear": { "type": "integer", "minimum": 1900, "maximum": 2100 }
            }
          },
          "publishedAt": { "type": "string", "format": "date-time" },
          "changelog": { "type": "string", "minLength": 1 },
          "sourceIds": {
            "type": "array",
            "minItems": 1,
            "items": { "type": "string", "pattern": "^src-[a-z0-9-]+$" }
          }
        }
      }
    }
  }
}
```

#### B. `schemas/sources.schema.json` (Provenance `RuleSource[]`)
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://lichviet.local/schemas/sources.schema.json",
  "title": "Lich Viet Rule Sources File",
  "type": "object",
  "additionalProperties": false,
  "required": ["rulesVersion", "schemaVersion", "generatedAt", "sources"],
  "properties": {
    "$schema": { "type": "string" },
    "rulesVersion": { "type": "string", "minLength": 1 },
    "schemaVersion": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$" },
    "generatedAt": {
      "type": "string",
      "pattern": "^\\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\\d|3[01])$"
    },
    "description": { "type": "string" },
    "sources": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "id",
          "sourceKey",
          "title",
          "publisher",
          "sourceType",
          "version",
          "license",
          "accessedAt",
          "status"
        ],
        "properties": {
          "id": { "type": "string", "pattern": "^src-[a-z0-9-]+$" },
          "sourceKey": { "type": "string", "pattern": "^src-[a-z0-9-]+$" },
          "title": { "type": "string", "minLength": 3 },
          "publisher": { "type": "string", "minLength": 2 },
          "sourceType": {
            "type": "string",
            "enum": [
              "legal-statute",
              "gov-announcement",
              "astronomical-ephemeris",
              "editorial-reference"
            ]
          },
          "version": { "type": "string", "minLength": 1 },
          "license": { "type": "string", "minLength": 3 },
          "reference": { "type": "string", "minLength": 1 },
          "accessedAt": {
            "type": "string",
            "pattern": "^\\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\\d|3[01])$"
          },
          "reviewedAt": {
            "type": "string",
            "pattern": "^\\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\\d|3[01])$"
          },
          "reviewedBy": { "type": "string", "minLength": 1 },
          "status": { "type": "string", "enum": ["draft", "published", "retired"] }
        }
      }
    }
  }
}
```

#### C. `schemas/holiday-rules.schema.json` (Chặn `month = 13` & ép `sourceIds`)
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://lichviet.local/schemas/holiday-rules.schema.json",
  "title": "Lich Viet Holiday Rules File",
  "type": "object",
  "additionalProperties": false,
  "required": ["rulesVersion", "schemaVersion", "generatedAt", "rules"],
  "properties": {
    "$schema": { "type": "string" },
    "rulesVersion": { "type": "string", "minLength": 1 },
    "schemaVersion": { "type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$" },
    "generatedAt": {
      "type": "string",
      "pattern": "^\\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\\d|3[01])$"
    },
    "description": { "type": "string" },
    "rules": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "id",
          "ruleKey",
          "title",
          "basis",
          "recurrence",
          "month",
          "day",
          "category",
          "leapMonthPolicy",
          "significance",
          "isOfficialDayOff",
          "sourceIds",
          "status"
        ],
        "properties": {
          "id": { "type": "string", "pattern": "^[a-z0-9-]+$" },
          "ruleKey": { "type": "string", "pattern": "^[a-z0-9-]+$" },
          "title": { "type": "string", "minLength": 1 },
          "shortNote": { "type": "string" },
          "basis": { "type": "string", "enum": ["solar", "lunar"] },
          "recurrence": { "type": "string", "enum": ["annual", "lunar-monthly"] },
          "month": { "type": ["integer", "null"], "minimum": 1, "maximum": 12 },
          "day": { "type": "integer", "minimum": 1, "maximum": 31 },
          "category": { "type": "string", "enum": ["public-holiday", "commemoration", "tradition"] },
          "leapMonthPolicy": { "type": "string", "enum": ["regular-only", "leap-only", "both"] },
          "significance": { "type": "string", "enum": ["major", "standard", "monthly-observance"] },
          "isOfficialDayOff": { "type": "boolean" },
          "effectiveFromYear": { "type": "integer", "minimum": 1900, "maximum": 2100 },
          "effectiveToYear": { "type": "integer", "minimum": 1900, "maximum": 2100 },
          "sourceIds": {
            "type": "array",
            "minItems": 1,
            "items": { "type": "string", "pattern": "^src-[a-z0-9-]+$" }
          },
          "status": { "type": "string", "enum": ["draft", "published", "retired"] }
        },
        "allOf": [
          {
            "if": { "properties": { "recurrence": { "const": "annual" } } },
            "then": { "properties": { "month": { "type": "integer", "minimum": 1, "maximum": 12 } } },
            "else": { "properties": { "month": { "type": "null" }, "basis": { "const": "lunar" } } }
          },
          {
            "if": { "properties": { "basis": { "const": "lunar" } } },
            "then": { "properties": { "day": { "type": "integer", "minimum": 1, "maximum": 30 } } }
          },
          {
            "if": { "properties": { "category": { "not": { "const": "public-holiday" } } } },
            "then": { "properties": { "isOfficialDayOff": { "const": false } } }
          }
        ]
      }
    }
  }
}
```

#### D. `schemas/holiday-override.schema.json` & `schemas/cultural-rules.schema.json`
- **`holiday-override.schema.json`:** Bắt buộc `rulesVersion`, `schemaVersion`, `generatedAt`, `targetYear` (`1900..2100`), `overrides[]` với `solarDate` kiểu `{ year, month: 1..12, day: 1..31 }` (tuyệt đối không dùng timestamp), `overrideType ∈ {"add-day-off", "replace-rule", "cancel", "annotate-swap"}`, quy tắc điều kiện `if overrideType ∈ ["replace-rule", "cancel"] then required: ["targetRuleKey"]`, và `if overrideType ∈ ["cancel", "annotate-swap"] then isOfficialDayOff: false`.
- **`cultural-rules.schema.json`:** Bắt buộc `rulesVersion`, `schemaVersion`, `generatedAt`, `status ∈ ["draft", "published", "retired"]`, cấu hình 3 mục `canChi`, `solarTerm`, `auspiciousHours` kèm `enabled: boolean`, `sourceIds[]` và trường `disclaimer` bắt buộc nguyên văn: *"Thông tin ngày tốt, giờ tốt dựa trên quan niệm văn hóa dân gian, chỉ mang tính tham khảo."*

### 5.4 Ví dụ File Tĩnh Minh họa Hợp lệ (Không bịa dữ liệu)

> **Nhãn bắt buộc:** Hai JSON dưới đây là **VÍ DỤ MINH HỌA CẤU TRÚC SCHEMA** cho mô hình không cần DB (`S07`). Giá trị `checksum` dùng chuỗi 64 ký tự hex minh họa; `verifiedSolarRange` giữ `null` vì chưa thực hiện `C03`–`C05`; `FR-07` (`canChi`, `solarTerm`, `auspiciousHours`) giữ `enabled: false` theo trạng thái mặc định an toàn trước Gate `G02`.

#### Ví dụ `manifest.json` (Minh họa)
```json
{
  "$schema": "./schemas/manifest.schema.json",
  "schemaVersion": "1.0.0",
  "activeVersion": "vn-cal-2026.0-draft",
  "updatedAt": "2026-12-17T00:00:00Z",
  "versions": [
    {
      "version": "vn-cal-2026.0-draft",
      "schemaVersion": "1.0.0",
      "engineCompatibility": ">=0.1.0 <2.0.0",
      "status": "draft",
      "checksum": "sha256:0000000000000000000000000000000000000000000000000000000000000000",
      "files": {
        "sources.json": "sha256:1111111111111111111111111111111111111111111111111111111111111111",
        "holiday-rules.json": "sha256:2222222222222222222222222222222222222222222222222222222222222222",
        "cultural-rules.json": "sha256:3333333333333333333333333333333333333333333333333333333333333333"
      },
      "supportedSolarRange": { "minSolarYear": 1901, "maxSolarYear": 2100 },
      "verifiedSolarRange": null,
      "changelog": "MINH HỌA CẤU TRÚC — Draft baseline trước Design Gate G02 và kiểm chứng C03–C05.",
      "sourceIds": ["src-vn-labor-code-2019"]
    }
  ]
}
```

#### Ví dụ `versions/vn-cal-2026.0-draft/cultural-rules.json` (Minh họa — `FR-07` khóa mặc định)
```json
{
  "$schema": "../../schemas/cultural-rules.schema.json",
  "rulesVersion": "vn-cal-2026.0-draft",
  "schemaVersion": "1.0.0",
  "generatedAt": "2026-12-17",
  "description": "MINH HỌA CẤU TRÚC — Mọi thành phần FR-07 mặc định tắt cho tới khi pass C07–C09 và được duyệt tại G02.",
  "status": "draft",
  "canChi": {
    "enabled": false,
    "conventionId": null,
    "sourceIds": []
  },
  "solarTerm": {
    "enabled": false,
    "astronomyProviderId": "astronomy-engine-2.1.19",
    "sourceIds": []
  },
  "auspiciousHours": {
    "enabled": false,
    "midnightConvention": null,
    "disclaimer": "Thông tin ngày tốt, giờ tốt dựa trên quan niệm văn hóa dân gian, chỉ mang tính tham khảo.",
    "sourceIds": []
  }
}
```

*(Các ví dụ minh họa của `sources.json`, `holiday-rules.json`, `holiday-overrides/2026.json` kế thừa trực tiếp cấu trúc trong [holiday-rules.md §3.3](./holiday-rules.md) và đã được bổ sung trường `sourceKey` trên `RuleSource` trong [data-dictionary.md](./data-dictionary.md).)*

### 5.5 Quy trình Kiểm định, Provenance, Publish & Rollback Không cần DB

1. **Validate 6 bước trước Publish (`F03` CLI & CI Gate):**
   - **Bước 1 — Schema Validation:** Kiểm tra toàn bộ JSON bằng Draft 2020-12 validator (`Ajv` hoặc `Zod` đối chiếu tương đương tại `F03`).
   - **Bước 2 — Civil Date & Domain Rules:** Kiểm tra `solarDate` trong `holiday-overrides` hợp lệ theo lịch Gregorian (từ chối `31/02`, `29/02/1900`), không có `month = 13`, `effectiveFromYear <= effectiveToYear`.
   - **Bước 3 — Referential Integrity & Provenance:** Kiểm tra tính duy nhất của `id`/`ruleKey`/`overrideKey`/`sourceKey`, và mọi `sourceId` tham chiếu bởi bản ghi `published` bắt buộc tồn tại trong `sources.json` ở trạng thái `published`.
   - **Bước 4 — Gate Safety (`FR-07` & `FR-06`):** Nếu một mục `FR-07` có `enabled === true`, bắt buộc có `sourceIds.length >= 1` và `conventionId`/`midnightConvention` khác `null`; nếu `isOfficialDayOff === true`, bắt buộc thuộc `public-holiday` (hoặc có `announcementRef`).
   - **Bước 5 — Checksum & Immutability:** Tính `sha256` chuẩn hóa (canonical JSON hoặc file bytes UTF-8) cho từng file và tổng hợp `checksum` trong `manifest.json`; cấm ghi đè nội dung thư mục `versions/<version>` đã có `status: "published"`.
   - **Bước 6 — Runtime Filtering (`FileRuleRepository`):** Khi khởi tạo `RuleSnapshot` cho ứng dụng, repository xác minh `activeVersion` có `status === "published"`, kiểm tra khớp `checksum` khi boot/load, và **lọc bỏ hoàn toàn** mọi bản ghi `draft`/`retired` (nếu không tìm thấy `RuleVersion` `published` hợp lệ → trả lỗi `DATA_UNAVAILABLE`).
2. **Rollback không cần DB:**
   - Do mỗi `RuleVersion` là một thư mục bất biến (`versions/vn-cal-2026.1/`, `versions/vn-cal-2026.2/`), việc rollback chỉ gồm 2 bước an toàn: (1) đổi `activeVersion` trong `manifest.json` về version liền trước (hoặc đánh dấu bản lỗi là `retired`), (2) deploy/restart app hoặc invalidate cache Next.js theo `rulesVersion` (`S13`).

---

## 6. Điểm Nối Sang `S08`, `S09`–`S10`, `S11` & `F03`

| Task đích | Đầu vào nhận từ `S07` | Lưu ý chuyển tiếp |
|---|---|---|
| **`S08`** (`ADR-DB-001`) | Kiến trúc `FileRuleRepository` + `ReleaseManifest` + `RuleVersion` + `RuleSnapshot` đã hoàn chỉnh | So sánh công bằng phương án *MVP Stateless File-based* (`S07`) vs *MySQL + Prisma Active Snapshot*; xác định điều kiện kích hoạt DB. |
| **`S09`–`S10`** (ERD & Physical DB) | Danh sách entity tham chiếu (`RuleSource`, `RuleVersion`, `HolidayRule`, `HolidayOverride`, `CulturalRuleSet`) và mọi constraint trong `data-dictionary.md` | Ánh xạ 1-1 sang `rule_sources`, `rule_versions`, `rule_version_sources`, `holiday_rules`, `holiday_overrides`, `calendar_rule_sets`, `active_rule_version`; giữ `Civil Date` thuần (cột `YEAR`/`TINYINT` hoặc `DATE` không TZ, **không** dùng `DATETIME`/`TIMESTAMP` cho `solar_date`). |
| **`S11`** (Interfaces & OpenAPI) | Bộ TypeScript contracts hợp nhất (§4) gồm `RuleSource`, `HolidayOverride` → `HolidayOccurrence.ruleKey`, và 4 optional fields của `S04` | Chuẩn hóa DTO response `/api/v1/calendar/*`, error mapping `fields`, và `meta.rulesVersion`. |
| **`F03`** (Schema & Seed MVP) | Cấu trúc thư mục `data/calendar/` + 5 JSON Schemas + quy trình validate 6 bước (§5) | Chỉ triển khai code validator & seed dữ liệu đã duyệt **sau khi `G02` được phê duyệt**. |

---

## 7. Giả định, Quyết định Đề xuất (`D-S07`) & Checklist Tự kiểm tra

### 7.1 Quyết định Đề xuất Cần Duyệt (`S08` / `S15` / `G02`)

| Mã quyết định | Nội dung | Phương án đề xuất (`Proposed`) | Phương án thay thế | Mốc chốt |
|---|---|---|---|---|
| **`D-S07-01`** | **Vị trí vật lý file dữ liệu tĩnh trong workspace** | Đặt tại `data/calendar/` ở root (hoặc `apps/web/data/calendar/` nếu đóng gói Docker riêng app), nạp qua `FileRuleRepository`; `packages/calendar-engine` không gọi `fs` trực tiếp. | Đặt bản sao JSON readonly trong `packages/calendar-engine/src/data/` (nhưng phải tách adapter đọc file khỏi core). | `S08`, `F01`, `F03` |
| **`D-S07-02`** | **Chiến lược MVP lưu trữ Reference Data** | File tĩnh versioned + SHA-256 manifest (`S07`) đủ đáp ứng MVP read-only, vừa là nguồn import/audit chuẩn nếu `S08` chốt bật MySQL + Prisma. | Dùng MySQL + Prisma lưu `RuleVersion` runtime ngay từ đầu (`MASTER_DESIGN.md` v1.2) — quyết định tại `S08`. | **`S08`** (`ADR-DB-001`) |
| **`D-S07-03`** | **Chuẩn hóa `occurrence.ruleKey` từ `HolidayOverride`** | Gán `occurrence.ruleKey = override.targetRuleKey ?? override.overrideKey` khi tạo occurrence từ `add-day-off` / `annotate-swap`. | Bắt buộc nhập thêm trường `ruleKey` riêng trên mọi `HolidayOverride`. | `S11`, `S15` |

### 7.2 Checklist Tự kiểm tra AC của `S07`

- [x] **Conceptual model đủ thực thể yêu cầu:** Bao phủ `SolarDate`, `LunarDate`, `DayInfo`, `MonthGrid` (+ `MonthCell`), `YearOverview` (+ `YearMonthSummary`), `HolidayRule`, `HolidayOverride`, `HolidayOccurrence` (`Occurrence`), `RuleSource`, `RuleVersion` (+ `ReleaseManifest`, `RuleSnapshot`, `CulturalRuleSet`).
- [x] **AC 1 — Có Data Dictionary đầy đủ (`field / type / range / required / example / constraint / source`):** Đã lập chi tiết toàn bộ trong [data-dictionary.md](./data-dictionary.md).
- [x] **AC 2 — Contract không trộn timestamp và civil date:** Đã định nghĩa quy tắc tách 3 lớp thời gian (§3) và áp dụng nhất quán trên toàn bộ kiểu TypeScript & JSON Schema.
- [x] **AC 3 — File tĩnh hợp lệ và version hóa được:** Đã đặc tả cấu trúc `manifest.json` + `versions/<version>/`, 5 JSON Schemas Draft 2020-12, ví dụ JSON hợp lệ có nhãn minh họa, kiểm tra checksum SHA-256, quy trình validate 6 bước và rollback không cần DB (§5).
- [x] **Đồng bộ Minor Notes từ `S04` & `S05`:** Đã đồng bộ `RuleSource`, quy tắc `add-day-off` `ruleKey` và 4 optional fields của `S04`.
- [x] **Tuân thủ Design Phase trước `G02`:** Không scaffold source code, không tạo DB/migration thật, không bịa ngày âm hay dùng `month = 13`.
