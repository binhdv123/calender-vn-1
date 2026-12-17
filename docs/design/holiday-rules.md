# Đặc tả Nguồn Dữ liệu Ngày lễ, Quy tắc & Quy trình Cập nhật (`FR-06`) — Lịch Việt

- **Task ID:** `S05`
- **Ngày lập:** `2026-12-17`
- **Trạng thái:** **`Proposed` (Chờ Reviewer Agent kiểm tra độc lập và Chủ dự án phê duyệt tại `S15` / `G02`)**
- **Phạm vi Phase:** Design Phase trước `G02` — tài liệu này đặc tả phân nhóm dữ liệu, schema, quy tắc tính/lọc/sắp xếp, nguồn/license, vòng đời `draft`/`published`/`retired`, cơ chế override theo năm và quy trình cập nhật `rulesVersion`; **không** scaffold source code hay tạo DB thật trước Design Gate `G02`.
- **Tài liệu tham chiếu:**
  - [MASTER_DESIGN.md](../MASTER_DESIGN.md) (v1.2, §3 `FR-06`, §5.3, §5.5, §7.3, §12 `SCR-06`, §18–§19)
  - [00-product-brief.md](../00-product-brief.md) (`A01` — `FR-06` là `P0`, `AC-06`)
  - [traceability.md](../requirements/traceability.md) (`A03` — `DATA-REF`, `FR-06`, `AC-06.1`–`AC-06.3`, `TC-011`)
  - [ADR-001-002-016.md](../adr/ADR-001-002-016.md) & [decision-log.md](../project/decision-log.md) (`A04` — `BLK-04` / `TBD-07`)
  - [lunar-calendar-sources.md](../research/lunar-calendar-sources.md) (`S01` — `DONE`)
  - [03-calendar-rules.md](../03-calendar-rules.md) & [ADR-005-006-007.md](../adr/ADR-005-006-007.md) (`S02` — `DONE`)
  - [calendar-engine.md](./calendar-engine.md) & [fixture-manifest.md](../research/fixture-manifest.md) (`S03` — `DONE`)
  - [ADR-014.md](../adr/ADR-014.md) *(đồng đầu ra của `S05`)*

---

## 1. Mục tiêu, Phạm vi & Nguyên tắc Bất biến (`DATA-REF`)

### 1.1 Mục tiêu của Đặc tả Ngày lễ (`FR-06`)
Cung cấp dữ liệu ngày lễ, ngày kỷ niệm và ngày truyền thống Việt Nam cho các màn hình `SCR-01` (Hôm nay), `SCR-02` (Lịch ngày), `SCR-03` (Lịch tháng), `SCR-04` (Lịch năm), `SCR-06` (Ngày lễ theo năm `/ngay-le`, `/ngay-le/YYYY`) và endpoint `GET /api/v1/calendar/holidays/{year}` với độ chính xác lịch pháp, minh bạch nguồn gốc và không gây hiểu nhầm về lịch nghỉ làm việc chính thức.

### 1.2 Nguyên tắc Bất biến (Hard Constraints)
1. **Dùng chung một Calendar Engine (`AC-06.1`):** Mọi ngày lễ âm lịch bắt buộc quy đổi sang ngày dương lịch thông qua `packages/calendar-engine` (`lunarToSolar` / `getLunarMonthOptions`) theo múi giờ chuẩn `Asia/Ho_Chi_Minh` (`UTC+7`). Tuyệt đối không hardcode bảng ngày dương thay cho công thức quy đổi đối với các ngày lễ lặp âm lịch cố định.
2. **Tách biệt rành mạch Ngày lễ Chính thức với Ngày Kỷ niệm & Truyền thống (`AC-06.3`):**
   - Không đánh đồng ngày kỷ niệm (`commemoration`) hoặc ngày truyền thống (`tradition`) là ngày nghỉ lễ hưởng nguyên lương.
   - Chỉ gắn `isOfficialDayOff = true` khi có căn cứ pháp lý công khai (Điều 112 Bộ luật Lao động 2019 hoặc thông báo chính thức của Thủ tướng Chính phủ / Bộ Nội vụ).
3. **Cấm suy đoán lịch nghỉ bù & ngày hoán đổi:**
   - Đối với các năm chưa có văn bản công bố lịch nghỉ hằng năm từ cơ quan Nhà nước có thẩm quyền (như ngày nghỉ liền kề Quốc khánh `01/09` hay `03/09`, lịch nghỉ 5 ngày Tết Âm lịch, ngày nghỉ bù khi trùng thứ Bảy/Chủ nhật, hoặc ngày làm việc bù hoán đổi), hệ thống **tuyệt đối không tự suy đoán** `"nghỉ X ngày"` hay tự sinh `HolidayOverride`.
   - Khi thiếu override cho năm `YYYY`, chỉ hiển thị các mốc ngày lễ cố định theo luật/quy tắc nền và hiển thị ghi chú minh bạch trên `SCR-06`: *"Chưa có thông báo lịch nghỉ bổ sung/nghỉ bù chính thức từ cơ quan Nhà nước cho năm này."*
4. **Quy tắc Tháng nhuận (`isLeapMonth`):**
   - Mặc định mọi ngày lễ âm lịch cố định sử dụng `leapMonthPolicy: "regular-only"` (chỉ tính ở tháng thường, **không** lặp lại vào tháng nhuận cùng số), trừ khi một quy tắc văn hóa được duyệt tường minh quy định `"leap-only"` hoặc `"both"`.
5. **Kiểm soát Công bố (`draft` vs `published`):**
   - Bản ghi có `status: "draft"` hoặc `"retired"`, hoặc thiếu `sourceIds` hợp lệ trong `RuleSnapshot.sources`, **không** được phép xuất hiện trong kết quả công khai (`Engine` / `API` / `UI`).
6. **Không sao chép nội dung có bản quyền:** Toàn bộ phần mô tả ngắn (nếu có) phải là nội dung tự biên tập hoặc dựa trên văn bản quy phạm pháp luật công khai của Nhà nước Việt Nam; không copy-paste bài viết từ website lịch bên thứ ba.

---

## 2. Phân nhóm 3 Danh mục & Quy tắc Tách Lịch Nghỉ Thực tế

### 2.1 Bảng Phân nhóm Chính thức (`HolidayCategory`)

| Mã nhóm (`category`) | Nhãn hiển thị UI (`SCR-06`) | Bản chất & Căn cứ | `isOfficialDayOff` | Quy tắc biên tập & hiển thị |
|---|---|---|---|---|
| **`public-holiday`** | **Ngày lễ** *(Ngày lễ, Tết chính thức)* | Các ngày lễ, Tết theo quy định pháp luật lao động Việt Nam (Điều 112 Bộ luật Lao động 2019 — Luật số `45/2019/QH14`) và lịch nghỉ hằng năm do Chính phủ / Bộ Nội vụ thông báo (`HolidayOverride`). | **`true`** *(khi nằm trong hiệu lực pháp luật theo năm & đúng ngày nghỉ quy định)* | Tách biệt **mốc cố định theo luật** (`basis: "solar" | "lunar"`) với **lịch nghỉ thực tế theo năm** (`HolidayOverride`, `dateBasis: "official-announcement"`). |
| **`commemoration`** | **Kỷ niệm** *(Ngày kỷ niệm)* | Ngày kỷ niệm lịch sử, ngày truyền thống ngành nghề, ngày lễ quốc tế được công nhận/kỷ niệm rộng rãi tại Việt Nam (vd: `08/03`, `27/07`, `20/10`, `20/11`, `22/12`...). | **`false`** *(luôn luôn)* | Không phải ngày nghỉ làm việc hưởng lương theo Điều 112 BLLĐ. Bộ danh mục chính thức được chốt và gắn nguồn tại `F03` theo phê duyệt của Chủ dự án (`D-S05-03`). |
| **`tradition`** | **Truyền thống** *(Ngày lễ truyền thống / Dân gian)* | Các ngày Tết cổ truyền, ngày lễ dân gian, văn hóa – tín ngưỡng phổ biến theo lịch âm Việt Nam (vd: Rằm tháng Giêng, Hàn Thực `03/03` âm, Phật Đản `15/04` âm, Đoan Ngọ `05/05` âm, Vu Lan `15/07` âm, Trung Thu `15/08` âm, Ông Công Ông Táo `23/12` âm) và tùy chọn **Mùng 1 / Rằm hằng tháng**. | **`false`** *(luôn luôn)* | Mặc định `leapMonthPolicy: "regular-only"` cho lễ truyền thống hằng năm; không trình bày như ngày nghỉ chính thức; tách rõ mức độ hiển thị (`significance`) để không làm nhiễu `YearOverview`. |

### 2.2 Tách biệt Mốc Luật định & Lịch Nghỉ Thực tế theo Năm

Một sai lầm phổ biến của các website lịch là gộp cứng quy tắc lịch sử hoặc đoán lịch nghỉ bù:
1. **Hiệu lực lịch sử (`effectiveFromYear` / `effectiveToYear`):**
   - Với phạm vi lịch sử dài `1901–2100` (hoặc `1900–2100`), một ngày lễ hiện đại **không** mặc nhiên là "ngày nghỉ chính thức theo BLLĐ 2019" ở năm `1920` hay `1980`:
     - Ví dụ: Ngày Giỗ Tổ Hùng Vương (`10/03` âm lịch) chỉ chính thức là ngày nghỉ lễ hưởng nguyên lương của Nhà nước CHXHCN Việt Nam từ **năm `2007`** (theo Luật sửa đổi, bổ sung Điều 73 BLLĐ số `74/2006/QH11`, hiệu lực `01/01/2007`); trước `2007`, mốc `10/03` âm có thể mang tính truyền thống/kỷ niệm chứ chưa phải `isOfficialDayOff: true` theo luật hiện hành.
     - Tương tự, kỳ nghỉ Quốc khánh **2 ngày** và Tết Âm lịch **5 ngày** được luật hóa tại BLLĐ 2012 (`2013+`) và BLLĐ 2019 (`2021+`).
   - Do đó, `HolidayRule` hỗ trợ trường tùy chọn `effectiveFromYear` / `effectiveToYear` (hoặc phân tách rõ `public-holiday` trong thời kỳ pháp luật tương ứng) để không gán nhãn pháp lý hiện đại sai lệch cho dữ liệu lịch sử quá khứ.
2. **Mốc cố định vs Lịch nghỉ thực tế (`HolidayOverride`):**
   - **Lớp nền (`HolidayRule`):** Định nghĩa các mốc bất biến hằng năm (Tết Dương lịch `01/01`, Mùng 1 Tết `01/01` âm, Giỗ Tổ Hùng Vương `10/03` âm, Chiến thắng `30/04`, Quốc tế Lao động `01/05`, Quốc khánh `02/09`).
   - **Lớp theo năm (`HolidayOverride`):** Chỉ tồn tại khi có thông báo chính thức của Thủ tướng Chính phủ / Bộ Nội vụ cho năm `YYYY` (ví dụ năm `2026`, Thông báo `9441/TB-BNV` quy định nghỉ Tết Âm lịch Bính Ngọ `16/02/2026`–`20/02/2026` và nghỉ Quốc khánh `01/09/2026`–`02/09/2026`, hoán đổi ngày làm việc thứ Hai `31/08/2026` sang thứ Bảy `22/08/2026`).
   - **Ngày hoán đổi làm việc (Workday Swap):** Nếu cơ quan Nhà nước thông báo hoán đổi một ngày thứ Bảy thành ngày làm việc bù cho ngày nghỉ nối dài, bản ghi `overrideType: "annotate-swap"` chỉ mang thông tin chú giải (`isOfficialDayOff: false`, không xếp vào ngày nghỉ lễ), hoặc lưu ở trường ghi chú nguồn năm để người dùng không hiểu nhầm thứ Bảy đó là ngày lễ.
   - **Khối doanh nghiệp vs Công chức:** Vì thông báo hằng năm của Bộ Nội vụ có thể khác nhau giữa khối cơ quan hành chính/sự nghiệp (`public-sector`) và khối doanh nghiệp (doanh nghiệp tự chọn phương án nghỉ Tết theo luật), mỗi `HolidayOverride` có trường `appliesTo: "all" | "public-sector" | "note-enterprise"` và `announcementRef` để hiển thị chính xác ngữ cảnh trên `SCR-06`.

### 2.3 Xử lý Ngày Rằm (`15`) và Mùng 1 (`01`) Âm lịch (`FR-06`)
Theo `MASTER_DESIGN.md` (§3 `FR-06`: *"kể cả rằm, mùng một nếu nằm trong loại sự kiện phù hợp"*), cần tránh hai thái cực:
- Không để thiếu Rằm / Mùng 1 khi người dùng tra cứu ngày hoặc xem lịch tháng/lễ truyền thống.
- Không làm ngập danh sách `YearOverview.majorHolidays` (`SCR-04`) hay danh sách lễ chính (`SCR-06`) bởi `24–26` dòng Rằm/Mùng 1 lặp lại.

**Giải pháp thiết kế:**
- Dùng trường `recurrence: "annual" | "lunar-monthly"` và `significance: "major" | "standard" | "monthly-observance"` trên `HolidayRule`:
  - Các ngày lễ lớn (`Tết Dương lịch`, `Tết Nguyên đán`, `Giỗ Tổ Hùng Vương`, `30/04`, `01/05`, `02/09`, `Trung Thu`...): `significance: "major"` hoặc `"standard"`.
  - Mùng 1 (`day: 1`) và Rằm (`day: 15`) hằng tháng âm lịch: `recurrence: "lunar-monthly"`, `month: null`, `category: "tradition"`, `significance: "monthly-observance"`, `isOfficialDayOff: false`.
  - **Quy tắc hiển thị mặc định theo màn hình:**
    - `SCR-01` / `SCR-02` (`DayInfo.holidays`): Hiển thị đầy đủ (gồm cả `monthly-observance` nếu ngày đó là Mùng 1 hoặc Rằm).
    - `SCR-03` (`MonthGrid`): Đánh dấu ngày lễ cho `major`/`standard`; Mùng 1 và Rằm đã thể hiện trực tiếp qua số âm (`1/MM`, `15`) và badge nhẹ nếu cần.
    - `SCR-04` (`YearOverview.majorHolidays`): Chỉ lọc `significance === "major"` (hoặc `category === "public-holiday"`), giữ danh sách tóm tắt gọn dưới `10–12` mốc/năm.
    - `SCR-06` (`/ngay-le/YYYY`): Mặc định hiển thị `annual` (`major` + `standard`), và cho phép người dùng bật bộ lọc/tùy chọn `"Bao gồm Mùng 1 & Rằm"` (hoặc xem riêng nhóm Truyền thống) tùy thiết kế chi tiết ở `U09`.

---

## 3. Schema Dữ liệu, Hợp đồng TypeScript & Ví dụ Minh họa

> **Đồng bộ hợp đồng với `S03` (`calendar-engine.md` §3.4):** Các interface dưới đây kế thừa cấu trúc cốt lõi từ `S03` (`HolidayRule`, `HolidayOverride`, `HolidayOccurrence`, `RuleSource`) và bổ sung các trường đặc tả nghiệp vụ `S05` (`ruleKey`, `recurrence`, `significance`, `effectiveFromYear`, `effectiveToYear`, `overrideType`, `targetYear`, `announcementRef`, `appliesTo`, `licenseUrl`, `reviewedBy`). Các mở rộng này sẽ được đồng bộ vào `data-model.md` (`S07`) và `interfaces.md` (`S11`).

### 3.1 Định nghĩa Kiểu TypeScript (`TypeScript Strict`)

```ts
export type RuleLifecycleStatus = "draft" | "published" | "retired";

export type RuleSourceType =
  | "legal-statute"         // Luật, Bộ luật, Nghị định
  | "gov-announcement"      // Thông báo chính thức Thủ tướng / Bộ Nội vụ / VPCP
  | "editorial-reference";  // Biên tập nội bộ dự án dựa trên tài liệu văn hóa VN

export interface RuleSource {
  readonly id: string;              // Vd: "src-vn-bllđ-2019" -> khuyến nghị ASCII kebab-case "src-vn-labor-code-2019"
  readonly title: string;           // Tên đầy đủ văn bản / nguồn
  readonly publisher: string;       // Cơ quan ban hành / tác giả (vd: "Quốc hội nước CHXHCN Việt Nam")
  readonly sourceType: RuleSourceType;
  readonly version: string;         // Số hiệu văn bản hoặc phiên bản biên tập (vd: "45/2019/QH14")
  readonly license: string;         // Vd: "Public Legal Text (VN)" hoặc "LichViet Editorial CC-BY/Internal"
  readonly reference?: string;      // URL công khai (chinhphu.vn, vbpl.vn...) hoặc trích dẫn tài liệu
  readonly accessedAt: string;      // ISO date YYYY-MM-DD ngày kiểm tra nguồn
  readonly reviewedAt?: string;     // ISO date YYYY-MM-DD ngày duyệt đưa vào snapshot
  readonly reviewedBy?: string;     // Người/phiên duyệt
  readonly status: RuleLifecycleStatus;
}

export type HolidayCategory = "public-holiday" | "commemoration" | "tradition";
export type HolidayBasis = "solar" | "lunar" | "official-announcement";
export type LeapMonthPolicy = "regular-only" | "leap-only" | "both";
export type HolidayRecurrence = "annual" | "lunar-monthly";
export type HolidaySignificance = "major" | "standard" | "monthly-observance";

export interface HolidayRule {
  readonly id: string;                     // ID bản ghi bất biến theo phiên bản
  readonly ruleKey: string;                // Khóa định danh nghiệp vụ ổn định qua các version, vd: "vn-hung-kings"
  readonly title: string;                  // Tên chuẩn tiếng Việt, vd: "Giỗ Tổ Hùng Vương"
  readonly shortNote?: string;             // Ghi chú ngắn gọn 1 câu (tự biên tập, không copy ngoài)
  readonly basis: "solar" | "lunar";
  readonly recurrence: HolidayRecurrence;  // "annual" (mỗi năm) | "lunar-monthly" (Mùng 1 / Rằm)
  readonly month: number | null;           // 1..12 nếu recurrence === "annual"; null nếu "lunar-monthly"
  readonly day: number;                    // 1..31 (solar) hoặc 1..30 (lunar)
  readonly category: HolidayCategory;
  readonly leapMonthPolicy: LeapMonthPolicy; // Mặc định "regular-only" cho lễ âm; bỏ qua với basis "solar"
  readonly significance: HolidaySignificance;
  readonly isOfficialDayOff: boolean;      // Chỉ true với ngày nghỉ theo luật trong phạm vi effectiveFromYear..ToYear
  readonly effectiveFromYear?: number;     // Năm dương lịch bắt đầu áp dụng (inclusive)
  readonly effectiveToYear?: number;       // Năm dương lịch kết thúc áp dụng (inclusive)
  readonly sourceIds: readonly string[];   // Bắt buộc >= 1 sourceId có status === "published"
  readonly status: RuleLifecycleStatus;    // Engine chỉ đọc "published"
}

export type HolidayOverrideType =
  | "add-day-off"     // Thêm ngày nghỉ liền kề / nghỉ Tết dài ngày / nghỉ bù theo thông báo năm
  | "replace-rule"    // Thay thế/cập nhật thông tin ngày lễ nền trong năm cụ thể
  | "cancel"          // Hủy/bỏ hiệu lực một ruleKey trong năm cụ thể
  | "annotate-swap";  // Ghi chú ngày làm việc bù hoán đổi (isOfficialDayOff = false)

export type OfficialDayOffScope = "all" | "public-sector" | "note-enterprise";

export interface HolidayOverride {
  readonly id: string;
  readonly overrideKey: string;            // Vd: "vn-2026-tet-day-1"
  readonly targetYear: number;             // Năm dương lịch áp dụng
  readonly overrideType: HolidayOverrideType;
  readonly targetRuleKey?: string;         // Bắt buộc nếu overrideType là "replace-rule" hoặc "cancel"
  readonly title: string;
  readonly solarDate: SolarDate;           // Ngày dương cụ thể theo thông báo chính thức
  readonly category: HolidayCategory;      // "public-holiday" (trừ annotate-swap có thể ghi chú riêng)
  readonly significance: HolidaySignificance;
  readonly isOfficialDayOff: boolean;      // false nếu overrideType === "cancel" hoặc "annotate-swap"
  readonly appliesTo?: OfficialDayOffScope;
  readonly announcementRef: string;        // Số hiệu công văn, vd: "Thông báo 9441/TB-BNV"
  readonly sourceIds: readonly string[];
  readonly status: RuleLifecycleStatus;
}

export interface HolidayOccurrence {
  readonly id: string;
  readonly ruleKey: string;
  readonly title: string;
  readonly shortNote?: string;
  readonly solarDate: SolarDate;
  readonly lunarDate: LunarDate;
  readonly category: HolidayCategory;
  readonly dateBasis: HolidayBasis;
  readonly significance: HolidaySignificance;
  readonly isOfficialDayOff: boolean;
  readonly appliesTo?: OfficialDayOffScope;
  readonly announcementRef?: string;
  readonly isLeapMonthOccurrence: boolean; // true nếu rơi vào tháng âm nhuận (khi leapMonthPolicy cho phép)
  readonly sourceIds: readonly string[];
  readonly rulesVersion: string;
}
```

### 3.2 Schema File Dữ liệu Nguồn Tĩnh (`JSON` Versioned Repository — đầu vào cho `F03` & Import MySQL)

Dữ liệu nguồn trong repository dự kiến đặt tại `apps/web/data/calendar/` (hoặc `packages/calendar-engine/src/data/` theo `F03`, chốt vị trí vật lý tại `S06`/`S07`):
- `sources.json` — danh sách `RuleSource[]`
- `holiday-rules.json` — danh sách `HolidayRule[]` (được version hóa)
- `holiday-overrides/<YYYY>.json` — danh sách `HolidayOverride[]` cho từng năm đã có văn bản chính thức

Mỗi file JSON bắt buộc có phần header metadata để tính checksum và validate schema trước khi build hoặc import vào MySQL:

```json
{
  "$schema": "./schemas/holiday-rules.schema.json",
  "rulesVersion": "vn-cal-2026.1-draft",
  "schemaVersion": "1.0.0",
  "generatedAt": "2026-12-17",
  "description": "MINH HỌA CẤU TRÚC SCHEMA — Không phải dataset phát hành chính thức trước khi duyệt tại F03/G02.",
  "rules": []
}
```

### 3.3 Ví dụ Minh họa Có Nhãn Rõ ràng (Không tự bịa dữ liệu)

> **Nhãn bắt buộc:** Các bản ghi JSON dưới đây là **VÍ DỤ MINH HỌA CẤU TRÚC SCHEMA** phục vụ review thiết kế `S05`. Dữ liệu lịch nghỉ năm `2026` bám theo văn bản thực tế đã tra cứu (`Luật 45/2019/QH14` và `Thông báo 9441/TB-BNV`), còn toàn bộ danh mục kỷ niệm/truyền thống đầy đủ sẽ được biên tập, kiểm chứng nguồn và duyệt xuất bản tại `F03` / `C06`.

#### Ví dụ A — Nguồn (`RuleSource` minh họa)
```json
[
  {
    "id": "src-vn-labor-code-2019",
    "title": "Bộ luật Lao động năm 2019 (Điều 112 — Nghỉ lễ, tết)",
    "publisher": "Quốc hội nước CHXHCN Việt Nam",
    "sourceType": "legal-statute",
    "version": "45/2019/QH14",
    "license": "Văn bản quy phạm pháp luật công khai (Public Legal Document)",
    "reference": "https://chinhphu.vn",
    "accessedAt": "2026-12-17",
    "reviewedAt": "2026-12-17",
    "status": "published"
  },
  {
    "id": "src-vn-bnv-2026-9441",
    "title": "Thông báo lịch nghỉ Tết Âm lịch và Quốc khánh năm 2026",
    "publisher": "Bộ Nội vụ (thừa ủy quyền Thủ tướng Chính phủ)",
    "sourceType": "gov-announcement",
    "version": "9441/TB-BNV",
    "license": "Thông báo hành chính công khai của cơ quan Nhà nước",
    "reference": "https://chinhphu.vn",
    "accessedAt": "2026-12-17",
    "reviewedAt": "2026-12-17",
    "status": "published"
  },
  {
    "id": "src-vn-editorial-traditions",
    "title": "Danh mục ngày truyền thống và kỷ niệm phổ biến tại Việt Nam (Biên tập Lịch Việt)",
    "publisher": "Nhóm biên tập dự án Lịch Việt",
    "sourceType": "editorial-reference",
    "version": "1.0-draft",
    "license": "Nội dung tự biên tập thuộc dự án Lịch Việt (MIT/Project Owned)",
    "accessedAt": "2026-12-17",
    "status": "draft"
  }
]
```

#### Ví dụ B — Quy tắc Lễ Nền (`HolidayRule` — gồm `public-holiday`, `commemoration`, `tradition`, `lunar-monthly` và ca `draft` bị chặn)
```json
[
  {
    "id": "rule-solar-new-year-v1",
    "ruleKey": "vn-tet-duong-lich",
    "title": "Tết Dương lịch",
    "basis": "solar",
    "recurrence": "annual",
    "month": 1,
    "day": 1,
    "category": "public-holiday",
    "leapMonthPolicy": "regular-only",
    "significance": "major",
    "isOfficialDayOff": true,
    "effectiveFromYear": 1945,
    "sourceIds": ["src-vn-labor-code-2019"],
    "status": "published"
  },
  {
    "id": "rule-hung-kings-v1",
    "ruleKey": "vn-gio-to-hung-vuong",
    "title": "Giỗ Tổ Hùng Vương",
    "shortNote": "Ngày Quốc lễ tưởng niệm các Vua Hùng (mùng 10 tháng 3 âm lịch).",
    "basis": "lunar",
    "recurrence": "annual",
    "month": 3,
    "day": 10,
    "category": "public-holiday",
    "leapMonthPolicy": "regular-only",
    "significance": "major",
    "isOfficialDayOff": true,
    "effectiveFromYear": 2007,
    "sourceIds": ["src-vn-labor-code-2019"],
    "status": "published"
  },
  {
    "id": "rule-teachers-day-v1",
    "ruleKey": "vn-ngay-nha-giao",
    "title": "Ngày Nhà giáo Việt Nam",
    "shortNote": "Ngày kỷ niệm tôn vinh ngành giáo dục (không phải ngày nghỉ lễ chính thức).",
    "basis": "solar",
    "recurrence": "annual",
    "month": 11,
    "day": 20,
    "category": "commemoration",
    "leapMonthPolicy": "regular-only",
    "significance": "standard",
    "isOfficialDayOff": false,
    "effectiveFromYear": 1982,
    "sourceIds": ["src-vn-editorial-traditions"],
    "status": "draft"
  },
  {
    "id": "rule-mid-autumn-v1",
    "ruleKey": "vn-tet-trung-thu",
    "title": "Tết Trung Thu",
    "shortNote": "Rằm tháng Tám âm lịch, chỉ tính ở tháng 8 thường nếu năm có tháng 8 nhuận.",
    "basis": "lunar",
    "recurrence": "annual",
    "month": 8,
    "day": 15,
    "category": "tradition",
    "leapMonthPolicy": "regular-only",
    "significance": "major",
    "isOfficialDayOff": false,
    "sourceIds": ["src-vn-editorial-traditions"],
    "status": "draft"
  },
  {
    "id": "rule-lunar-ram-monthly-v1",
    "ruleKey": "vn-ngay-ram-hang-thang",
    "title": "Ngày Rằm âm lịch",
    "basis": "lunar",
    "recurrence": "lunar-monthly",
    "month": null,
    "day": 15,
    "category": "tradition",
    "leapMonthPolicy": "both",
    "significance": "monthly-observance",
    "isOfficialDayOff": false,
    "sourceIds": ["src-vn-editorial-traditions"],
    "status": "draft"
  }
]
```
*(Ghi chú minh họa: Trong ví dụ trên, 3 bản ghi gắn `src-vn-editorial-traditions` đang ở `status: "draft"` nên Engine **không** render ra public cho tới khi bộ nguồn biên tập được duyệt và chuyển sang `status: "published"` tại `F03`/`G02`.)*

#### Ví dụ C — Override Lịch Nghỉ Thực tế Năm `2026` (`HolidayOverride` minh họa theo `9441/TB-BNV`)
```json
[
  {
    "id": "ovr-2026-tet-1",
    "overrideKey": "vn-2026-tet-29-chap",
    "targetYear": 2026,
    "overrideType": "add-day-off",
    "title": "Nghỉ Tết Âm lịch Bính Ngọ (29 tháng Chạp Ất Tỵ)",
    "solarDate": { "year": 2026, "month": 2, "day": 16 },
    "category": "public-holiday",
    "significance": "major",
    "isOfficialDayOff": true,
    "appliesTo": "public-sector",
    "announcementRef": "Thông báo 9441/TB-BNV",
    "sourceIds": ["src-vn-bnv-2026-9441"],
    "status": "published"
  },
  {
    "id": "ovr-2026-quoc-khanh-adj",
    "overrideKey": "vn-2026-quoc-khanh-01-09",
    "targetYear": 2026,
    "overrideType": "add-day-off",
    "title": "Nghỉ lễ Quốc khánh (ngày liền kề trước 02/09)",
    "solarDate": { "year": 2026, "month": 9, "day": 1 },
    "category": "public-holiday",
    "significance": "major",
    "isOfficialDayOff": true,
    "appliesTo": "public-sector",
    "announcementRef": "Thông báo 9441/TB-BNV",
    "sourceIds": ["src-vn-bnv-2026-9441"],
    "status": "published"
  },
  {
    "id": "ovr-2026-quoc-khanh-swap",
    "overrideKey": "vn-2026-swap-22-08",
    "targetYear": 2026,
    "overrideType": "annotate-swap",
    "title": "Ngày làm việc bù cho thứ Hai 31/08/2026 (dịp Quốc khánh)",
    "solarDate": { "year": 2026, "month": 8, "day": 22 },
    "category": "public-holiday",
    "significance": "standard",
    "isOfficialDayOff": false,
    "appliesTo": "public-sector",
    "announcementRef": "Thông báo 9441/TB-BNV",
    "sourceIds": ["src-vn-bnv-2026-9441"],
    "status": "published"
  }
]
```

---

## 4. Thuật toán Đánh giá Quy tắc, Xử lý Tháng Nhuận, Sort & Deduplication

### 4.1 Luồng Xử lý Chuẩn của `getHolidays(solarYear)`
Đầu vào: `solarYear` (số nguyên trong `[minSolarYear .. maxSolarYear]`), `RuleSnapshot` (`sources`, `holidayRules`, `holidayOverrides`, `rulesVersion`), và bộ chuyển đổi nội bộ của `CalendarEngine`.

1. **Bước 1 — Validate Năm & Lọc Bản ghi Đạt chuẩn `published`:**
   - Nếu `solarYear` ngoài `[minSolarYear .. maxSolarYear]`, trả `{ ok: false, code: "OUT_OF_SUPPORTED_RANGE" }`.
   - Tạo tập `validSourceIds`: chỉ gồm các `RuleSource` có `status === "published"`.
   - Chỉ giữ các `HolidayRule` có `status === "published"`, `sourceIds.length > 0`, và mọi `sourceId` đều thuộc `validSourceIds`.
   - Lọc theo hiệu lực lịch sử: bỏ qua rule nếu `effectiveFromYear !== undefined && solarYear < effectiveFromYear` hoặc `effectiveToYear !== undefined && solarYear > effectiveToYear`.

2. **Bước 2 — Đánh giá `HolidayRule` Hệ Dương (`basis: "solar"`):**
   - Kiểm tra ngày `(solarYear, rule.month, rule.day)` bằng `validateSolarDate` (ví dụ rule ngày `29/02` nếu có sẽ tự bỏ qua ở năm thường).
   - Gọi `solarToLunar(solarDate)` để gắn kèm `lunarDate` chính xác.
   - Tạo `HolidayOccurrence` với `dateBasis: "solar"`, `isLeapMonthOccurrence: lunarDate.isLeapMonth`.

3. **Bước 3 — Đánh giá `HolidayRule` Hệ Âm (`basis: "lunar"`):**
   - **Xử lý giao năm âm – dương:** Một ngày lễ âm diễn ra trong năm dương `solarYear` có thể thuộc `lunarYear = solarYear - 1` (như ngày `23/12` âm lịch hoặc Tết ở đầu tháng `01/02` dương) hoặc `lunarYear = solarYear` (hầu hết các lễ trong năm). Để tổng quát cho toàn dải, duyệt `lunarYear ∈ [solarYear - 1, solarYear]` (riêng trường hợp hiếm đầu năm `solarYear` cần mở rộng biên nếu kiểm tra `solarYear + 1` khi `solarYear < maxSolarYear` — về nguyên tắc lịch sử VN Tết không rơi trước `21/01` nên `lunarYear` tại `31/12/solarYear` luôn là `solarYear` hoặc `solarYear - 1`; duyệt `[solarYear - 1, solarYear]` bao phủ đầy đủ 100%).
   - Với mỗi `lunarYear`, gọi `getLunarMonthOptions(lunarYear)` từ tầng `lunar`:
     - **Nếu `recurrence === "annual"`:** Tìm các tháng có `option.month === rule.month` thỏa `leapMonthPolicy`:
       - `"regular-only"`: chỉ lấy `option.isLeapMonth === false`.
       - `"leap-only"`: chỉ lấy `option.isLeapMonth === true`.
       - `"both"`: lấy cả tháng thường và tháng nhuận (nếu năm đó có nhuận tháng này).
     - **Nếu `recurrence === "lunar-monthly"`:** Duyệt toàn bộ 12 hoặc 13 `LunarMonthOption` trong `lunarYear`, lọc theo `leapMonthPolicy` (`"regular-only"` hoặc `"both"`).
     - Kiểm tra `rule.day <= option.daysInMonth` (ví dụ nếu có rule ngày `30` tháng Chạp ở năm tháng Chạp thiếu `29` ngày — không tự đổi thành `29` nếu không có quy tắc thay thế tường minh! *Lưu ý nghiệp vụ:* đối với **Giao thừa**, nếu muốn hiển thị đêm Giao thừa bất kể 29 hay 30 tháng Chạp, phải thiết kế rule `lastDayOfLunarYear` hoặc xử lý ở tầng `HolidayRule` với ngày cuối tháng Chạp `option.daysInMonth` chứ không hardcode `day: 30`!).
     - Gọi `lunarToSolar({ year: lunarYear, month: option.month, day: targetDay, isLeapMonth: option.isLeapMonth })`.
     - **Lọc biên dương:** Chỉ giữ kết quả nếu `ok === true` **và** `data.year === solarYear`.

4. **Bước 4 — Áp dụng `HolidayOverride[]` Theo Năm (`targetYear === solarYear`):**
   - Chỉ lấy `HolidayOverride` có `status === "published"`, `targetYear === solarYear`, và mọi `sourceId` thuộc `validSourceIds`.
   - Áp dụng theo thứ tự ưu tiên `overrideType`:
     1. **`cancel`:** Xóa các occurrence phát sinh từ `HolidayRule` có `ruleKey === override.targetRuleKey` (nếu `override.solarDate` khớp, hoặc toàn bộ năm nếu trùng sự kiện).
     2. **`replace-rule`:** Thay thế `title`, `category`, `isOfficialDayOff`, `appliesTo`, `announcementRef`, `sourceIds` cho occurrence có `ruleKey === override.targetRuleKey` (chuyển `dateBasis: "official-announcement"`).
     3. **`add-day-off`:** Bổ sung occurrence mới tại `override.solarDate` (tính `lunarDate = solarToLunar(override.solarDate)`), gắn `dateBasis: "official-announcement"`.
     4. **`annotate-swap`:** Đưa vào danh sách với `isOfficialDayOff: false` (hoặc tách trường ghi chú trên `SCR-06` tùy UI `U09` — đảm bảo không bao giờ đếm vào ngày nghỉ lễ).

5. **Bước 5 — Deduplication (Chống Trùng lặp Đúng Nghiệp vụ):**
   - **Khóa dedup duy nhất:** `dedupKey = "${occurrence.ruleKey}::${occurrence.solarDate.year}-${occurrence.solarDate.month}-${occurrence.solarDate.day}"`.
   - **Bảo toàn đa sự kiện cùng ngày:** Nếu hai sự kiện **khác `ruleKey`** rơi vào cùng một ngày dương lịch (ví dụ `Giỗ Tổ Hùng Vương 10/03 âm` trùng `30/04` hoặc `01/05` dương lịch trong một số năm, hoặc `Rằm` trùng `Quốc khánh 02/09`), **tuyệt đối giữ cả hai** trong mảng kết quả, không ghi đè mất sự kiện nào (`FR-06` Edge Case 1).
   - Nếu có trùng chính xác cùng `dedupKey` (do dữ liệu nguồn nhập lặp), giữ bản ghi có độ ưu tiên cao hơn (`official-announcement` > `lunar` > `solar`) hoặc báo lỗi khi validate file nguồn ở `F03`.

6. **Bước 6 — Sắp xếp Ổn định (Deterministic Sort):**
   So sánh cặp `(a, b)` theo thứ tự từ trên xuống:
   1. `compareSolarDates(a.solarDate, b.solarDate)` tăng dần (từ `01/01` đến `31/12`).
   2. `categoryPriority`: `"public-holiday" (0) < "commemoration" (1) < "tradition" (2)`.
   3. `isOfficialDayOff`: `true` đứng trước `false`.
   4. `significancePriority`: `"major" (0) < "standard" (1) < "monthly-observance" (2)`.
   5. `ruleKey` tăng dần theo thứ tự từ điển ASCII (`a.ruleKey < b.ruleKey ? -1 : a.ruleKey > b.ruleKey ? 1 : 0`).

### 4.2 Tối ưu Hiệu năng & Truy vấn Theo Ngày / Tháng (`Zero N+1`)
- Trong một phiên `CalendarEngine` context (`rulesVersion` bất biến), `getHolidays(solarYear)` có thể memoize theo `solarYear` trong `Map<number, readonly HolidayOccurrence[]>` gắn với context (không dùng global cache ngoài context).
- `getDayInfo(solarDate)` và `getMonthGrid(year, month)` tái sử dụng kết quả `getHolidays(solarDate.year)` được lập chỉ mục theo chuỗi `"YYYY-MM-DD"`, đạt độ phức tạp tra cứu $O(1)$ cho mỗi ô lịch thay vì tính lại toàn bộ `HolidayRule[]` cho từng ngày.

---

## 5. Nguồn Dữ liệu, License & Quy trình Biên tập / Version Hóa

### 5.1 Bảng Nguồn Dữ liệu & Tình trạng Bản quyền (`RuleSource` Catalog)

| `sourceId` | Nguồn dữ liệu / Cơ quan | Link / Tài liệu gốc | Ngày kiểm tra | License / Tình trạng pháp lý | Phạm vi áp dụng |
|---|---|---|---|---|---|
| `src-vn-labor-code-2019` | **Bộ luật Lao động năm 2019** (Điều 112 — Luật số `45/2019/QH14`) | `https://chinhphu.vn` / `https://vbpl.vn` | `2026-12-17` | Văn bản quy phạm pháp luật công khai của Nhà nước CHXHCN Việt Nam (không thuộc đối tượng bảo hộ quyền tác giả theo Điều 15 Luật SHTT VN) | Căn cứ pháp lý cho nhóm `public-holiday` (Tết Dương lịch, Tết Âm lịch, Giỗ Tổ Hùng Vương, 30/4, 1/5, 2/9). |
| `src-vn-historical-labor-laws` | **BLLĐ 1994, Luật `74/2006/QH11` (bổ sung Giỗ Tổ từ `2007`), BLLĐ 2012** | `https://vbpl.vn` / `https://chinhphu.vn` | `2026-12-17` | Văn bản quy phạm pháp luật công khai | Căn cứ xác định `effectiveFromYear` / `effectiveToYear` lịch sử cho `isOfficialDayOff`. |
| `src-vn-gov-announcements` | **Thông báo lịch nghỉ lễ, Tết hằng năm** của Thủ tướng Chính phủ / Văn phòng Chính phủ / Bộ Nội vụ *(vd: Thông báo `9441/TB-BNV` cho năm `2026`)* | `https://chinhphu.vn` / Cổng TTĐT Bộ Nội vụ | `2026-12-17` | Văn bản hành chính thông báo công khai của cơ quan Nhà nước | Nguồn duy nhất hợp lệ để tạo `HolidayOverride` hằng năm (nghỉ Tết 5 ngày, ngày liền kề 2/9, nghỉ bù, hoán đổi). |
| `src-vn-editorial-commemorations` | **Danh mục Ngày Kỷ niệm & Truyền thống Việt Nam** *(nhóm biên tập Lịch Việt tự tổng hợp từ các mốc văn hóa – lịch sử phổ thông & ngày lễ quốc tế công cộng)* | Nội bộ repo (`docs/` & dataset `F03`) | `2026-12-17` | Tự biên tập (không copy-paste văn bản có bản quyền của bên thứ ba) | Nguồn cho `commemoration` và `tradition` (chờ Chủ dự án duyệt danh mục cụ thể tại `F03`/`G02`). |

### 5.2 Vòng đời Dữ liệu (`draft` → `published` → `retired`) & Kiểm soát Xuất bản

```mermaid
flowchart LR
  D["draft (Đang biên tập / Chờ đối chiếu)"] -->|Validate schema + sourceIds + Review| P["published (Đang hiệu lực trong RuleSnapshot)"]
  P -->|Hết hiệu lực / Có bản thay thế mới| R["retired (Lưu vết audit, không render public)"]
```

1. **`draft`:** Dữ liệu mới soạn (hoặc lịch nghỉ năm mới chưa có thông báo chính thức cuối cùng). Được phép lưu trong nhánh phát triển/file biên tập để review, nhưng **bị Engine và API lọc bỏ hoàn toàn** khi render public.
2. **`published`:** Chỉ chuyển sang `published` khi thỏa đồng thời **4 điều kiện**:
   - Đạt JSON Schema validation (không sai kiểu, không `month = 13`, ngày dương/âm hợp lệ).
   - Có ít nhất 1 `sourceId` ở trạng thái `published` trong `sources.json`.
   - Đối với `public-holiday` (`isOfficialDayOff = true`): có số hiệu văn bản pháp luật hoặc số hiệu thông báo Nhà nước (`announcementRef`).
   - Có ít nhất 1 ca test / regression fixture tương ứng trong bộ test (`C06` / `Q01`).
3. **`retired`:** Khi một quy tắc bị thay thế bởi phiên bản mới hoặc hết hiệu lực lịch sử, **không xóa cứng** bản ghi cũ để giữ lịch sử audit/rollback; chuyển `status: "retired"` và tăng `rulesVersion`.

### 5.3 Quy trình Sửa lỗi, Cập nhật Hằng năm & Version Hóa (`ADR-016` §3 & `ADR-DB-001`)

#### A. Cập nhật lịch nghỉ lễ hằng năm (khi Chính phủ / Bộ Nội vụ ban hành thông báo mới)
1. Biên tập viên / Developer tạo file `holiday-overrides/<YYYY>.json` với `status: "draft"` và bản ghi `RuleSource` chứa số hiệu thông báo chính thức (`announcementRef`), link `chinhphu.vn`, ngày truy cập.
2. Viết fixture kiểm chứng ngày dương – âm khớp với thông báo (ví dụ `2026-02-16` = `29 tháng Chạp Ất Tỵ`) trong bộ test `holidays`.
3. Chạy CLI validator (kiểm tra schema, `sourceIds`, không trùng `overrideKey`, không gán nhầm `isOfficialDayOff`).
4. Đổi `status` sang `"published"`, nâng `rulesVersion` theo quy ước SemVer/Snapshot (ví dụ `vn-cal-2026.1` → `vn-cal-2026.2`), cập nhật checksum manifest.
5. Ở môi trường MySQL (`ADR-DB-001`, chi tiết tại `S08`–`S10`): chạy script import idempotent vào `rule_versions` mới → atomic switch `active_rule_version` → invalidate cache Next.js/CDN (`S13`) theo tag `holidays` và `rulesVersion`.

#### B. Sửa lỗi dữ liệu ngày lễ đã công bố (Hotfix & Rollback)
1. Ghi nhận sai lệch kèm bằng chứng nguồn chính thức (`chinhphu.vn` / văn bản Nhà nước).
2. Bổ sung **regression fixture** tái hiện lỗi trước khi sửa.
3. Tạo `RuleSnapshot` mới với bản ghi đã sửa, đánh dấu bản ghi sai trước đó là `retired` hoặc cập nhật bản mới kèm tăng `rulesVersion` + changelog.
4. Chạy lại toàn bộ test (`C06` + `Q01` + `Q03`) đạt 100% pass trước khi publish; nếu phát hiện sự cố sau publish, trỏ `active_rule_version` về `rule_version_id` liền trước để rollback tức thì.

---

## 6. Kế hoạch Kiểm thử & Fixture `C06` / `Q01` / `Q03`

Bộ test của `packages/calendar-engine` (`tests/unit/holidays/` & `tests/fixtures/holidays-golden.json`) tại `C06` bắt buộc kiểm chứng tối thiểu các nhóm sau:
1. **Quy đổi ngày lễ âm sang ngày dương (`AC-06.1`):**
   - Kiểm chứng Mùng 1 Tết, Giỗ Tổ Hùng Vương (`10/03` âm), Tết Trung Thu (`15/08` âm), Ông Công Ông Táo (`23/12` âm) qua ít nhất `5` năm dương lịch khác nhau (bao gồm năm có Tết rơi vào tháng 1 như `1985` `21/01/1985`, năm rơi vào tháng 2 như `2007` `17/02/2007` và `2026` `17/02/2026`).
2. **Xử lý giao năm âm – dương (`23/12` âm & Tết):**
   - Kiểm chứng `getHolidays(2026)` trả về cả `23/12` năm âm `2025` (rơi vào tháng `02/2026`) **lẫn** không bỏ sót nếu một năm dương lịch có `23/12` âm rơi vào tháng `01` và một `23/12` âm rơi vào tháng `12` cùng một năm dương lịch!
3. **Chính sách Tháng Nhuận (`leapMonthPolicy`):**
   - Trong năm có tháng nhuận (vd năm `2025` nhuận tháng 6, năm `2033` nhuận tháng 11, hoặc năm có nhuận tháng 3 / tháng 8 trong dải `1901–2100`):
     - Rule có `leapMonthPolicy: "regular-only"` **chỉ xuất hiện 1 lần** ở tháng thường, **không** lặp ở tháng nhuận.
     - Rule có `leapMonthPolicy: "both"` (như Rằm/Mùng 1 nếu cấu hình `"both"`) xuất hiện ở **cả** tháng thường và tháng nhuận với `isLeapMonthOccurrence: true` ở tháng nhuận.
4. **Đa sự kiện cùng ngày & Sort ổn định (`FR-06` Edge Case 1):**
   - Giả lập/test năm thực tế có lễ âm và lễ dương trùng nhau trên cùng một `SolarDate` (ví dụ `10/03` âm trùng `30/04` hoặc `01/05`, hoặc Rằm trùng `02/09`): xác nhận **không** bị dedup mất sự kiện, và thứ tự sắp xếp luôn đặt `public-holiday` trước `commemoration` trước `tradition`.
5. **Chính sách `draft` / `retired` / thiếu `sourceIds` & `HolidayOverride`:**
   - Bản ghi `draft` hoặc `retired` tuyệt đối không xuất hiện ở `getHolidays`.
   - Test `HolidayOverride` (`add-day-off`, `replace-rule`, `cancel`, `annotate-swap`) trên dữ liệu mẫu năm `2026` (`9441/TB-BNV`): kiểm tra `isOfficialDayOff === true` cho ngày nghỉ và `false` cho ngày làm việc bù hoán đổi (`annotate-swap`).
   - Test năm chưa có override (vd `2030`): chỉ trả các mốc cố định theo luật, không sinh ngày nghỉ bù giả.
6. **Hiệu lực lịch sử (`effectiveFromYear`):**
   - Kiểm tra `getHolidays(1995)` không gán `isOfficialDayOff: true` cho quy tắc Giỗ Tổ Hùng Vương áp dụng từ `2007` theo Luật `74/2006/QH11`.

---

## 7. Danh sách Quyết định Cần Chủ Dự án Duyệt (`S05` → `S15` / `G02`)

| Mã quyết định | Nội dung cần Chủ dự án xác nhận | Phương án đề xuất (`Proposed`) | Phương án thay thế | Mốc chốt |
|---|---|---|---|---|
| **`D-S05-01`** (`ADR-014`) | **Nguồn công bố ngày lễ & lịch nghỉ chính thức** | Dùng **Bộ luật Lao động 2019 (`45/2019/QH14`)** làm lớp nền cố định + **Thông báo Thủ tướng / Bộ Nội vụ (`chinhphu.vn`)** làm `HolidayOverride` theo năm; cấm suy đoán năm chưa có thông báo. | Chỉ hiển thị các mốc cố định theo luật, bỏ qua override lịch nghỉ dài ngày theo năm (kém hữu ích với người dùng tra cứu). | `S15`, `G02` |
| **`D-S05-02`** (`ADR-014`) | **Xử lý ngày Rằm (`15`) & Mùng 1 (`01`) âm lịch** | Mô hình hóa bằng `recurrence: "lunar-monthly"`, `category: "tradition"`, `significance: "monthly-observance"`, `leapMonthPolicy: "both"` (hoặc `"regular-only"` tùy duyệt); hiển thị trên `SCR-01`/`SCR-02` và bộ lọc `SCR-06`, **ẩn** khỏi `YearOverview.majorHolidays`. | Chỉ hiển thị Rằm/Mùng 1 ở UI từ `lunar.day === 1 \|\| 15`, không đưa vào `HolidayRule`. | `S15`, `G02` |
| **`D-S05-03`** (`ADR-014`) | **Phạm vi danh mục Kỷ niệm & Truyền thống (`commemoration` / `tradition`) ở MVP** | Chỉ seed bộ danh mục **tự biên tập gọn (~15–25 mốc phổ biến nhất tại VN)** có nguồn rõ ràng và được Chủ dự án duyệt danh sách trước `F03`; **không** import ồ ạt hàng trăm ngày lễ nước ngoài/ngành nhỏ chưa kiểm chứng. | Chỉ phát hành 6 nhóm ngày lễ chính thức + các Tết truyền thống chính (~10 mốc) ở đợt đầu. | `F03`, `G02` |
| **`D-S05-04`** (`ADR-014`) | **Hiển thị ngày làm việc bù hoán đổi (`annotate-swap`) & phạm vi `public-sector`** | Cho phép ghi chú rõ phạm vi áp dụng (`appliesTo: "public-sector"`) và tách ngày làm việc bù khỏi `isOfficialDayOff: true` để tránh hiểu nhầm. | Không hiển thị ngày hoán đổi trên lịch ngày, chỉ ghi trong chú thích văn bản của năm đó trên `SCR-06`. | `U09`, `S15` |
