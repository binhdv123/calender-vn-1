# Calendar Rules & Provenance — Lịch Việt

- **Task ID:** `S02` *(khung nền tảng phạm vi năm, múi giờ, ngày dân dụng và thuật toán âm lịch Việt Nam; phần `FR-07` bổ sung tại `S04` và `FR-06` bổ sung tại `S05`)*
- **Ngày lập:** `2026-12-17`
- **Trạng thái:** **`Proposed` (Chờ Reviewer Agent & Chủ dự án phê duyệt tại `S15`/`G02`)**
  - **Cảnh báo bắt buộc:** Tài liệu này **KHÔNG** tuyên bố dải `1900–2100` đã đúng hay đã được kiểm chứng. Mọi dải năm phát hành là đề xuất thiết kế dựa trên nguồn đối chiếu hiện có và chỉ được công bố sau khi vượt qua bộ kiểm chứng độc lập tại `C03`–`C05` và `Q01`.
- **Tài liệu tham chiếu:**
  - [MASTER_DESIGN.md](./MASTER_DESIGN.md) (v1.2, §5.1–§5.6)
  - [00-product-brief.md](./00-product-brief.md) (`A01`)
  - [traceability.md](./requirements/traceability.md) (`A03`)
  - [ADR-001-002-016.md](./adr/ADR-001-002-016.md) (`A04`)
  - [lunar-calendar-sources.md](./research/lunar-calendar-sources.md) (`S01` — `DONE`)
  - [ADR-005-006-007.md](./adr/ADR-005-006-007.md) (`S02`)

---

## 1. Phiên bản Quy tắc & Tình trạng Xác minh (Versioning & Verification Status)

| Thuộc tính | Giá trị hiện tại (`S02`) | Ghi chú |
|---|---|---|
| `engineContractVersion` | `0.1.0-design` *(chưa code)* | Chỉ triển khai code sau Design Gate `G02` |
| `rulesVersion` | `vn-cal-2026.0-draft` | Quy ước format: `<scope>-<YYYY>.<minor>` khi publish snapshot (`F03`/`S07`) |
| `targetSolarRange` | `1900–2100` | Mục tiêu từ `MASTER_DESIGN.md` (§5.1) — **không phải cam kết đã đúng** |
| `proposedReleaseRange` | **`1901–2100` (`Proposed` Phương án A)** | Dựa trên độ phủ song song của NASA `UT` (`1900–2100`) và HKO (`1901–2100`); xem §3 |
| `verifiedSolarRange` | **`Chưa có (0 năm đã verify bằng code/test)`** | Sẽ cập nhật bằng thực nghiệm sau `C03`–`C05` & `Q01` |
| `timezone` | `Asia/Ho_Chi_Minh` (`UTC+7`, không DST) | `Accepted` tại `A01` |
| `weekStartsOn` | `1` (**Thứ Hai**) | `Accepted` tại `A01` (`weekday`: `1 = T2 .. 7 = CN`) |
| `fr07Status` | **`unavailable` (chờ đặc tả `S04` & Gate `FR-07`)** | Can Chi, Tiết khí, Giờ Hoàng đạo chốt quy ước tại `S04` (`ADR-008`) |

---

## 2. Nguyên tắc Ngày Dân dụng (Civil Date), Lịch Gregorian & Giờ Hiện tại

### 2.1 Mô hình Ngày Dân dụng (Không dùng Timestamp)
1. Mọi đầu vào/đầu ra trong `packages/calendar-engine` sử dụng kiểu ngày dân dụng thuần túy (**Civil Date**), **tuyệt đối không** dùng Unix timestamp, mili-giây hoặc đối tượng `Date` gắn múi giờ địa phương của máy tính:
   - `SolarDate = { year: number; month: number; day: number }` (trong đó `month ∈ [1..12]`, `day ∈ [1..daysInMonth]`).
   - `LunarDate = { year: number; month: number; day: number; isLeapMonth: boolean }` (trong đó `month ∈ [1..12]`, `day ∈ [1..29|30]`, `isLeapMonth` bắt buộc rõ ràng).
2. Mọi phép toán số học ngày dương (`addSolarDays`, `compareSolarDates`, `getWeekday`, số ngày trong tháng) thực hiện bằng số nguyên ngày dân dụng xác định (ví dụ Julian Day Number / Rata Die nguyên cho civil date) để cho cùng một kết quả trên mọi môi trường chạy (Docker UTC, máy dev, trình duyệt ở nước ngoài).

### 2.2 Quy tắc Lịch Dương (Gregorian Strict Validation)
- **Hệ lịch:** Toàn bộ dải mục tiêu `1900–2100` nằm trọn trong kỷ nguyên **lịch Gregorian** hiện đại (không giao biên chuyển đổi Julian → Gregorian năm 1582).
- **Quy tắc năm nhuận dương lịch:** Năm `Y` là năm nhuận (`366` ngày, tháng 2 có `29` ngày) khi và chỉ khi:
  - `(Y % 4 === 0 && Y % 100 !== 0) || (Y % 400 === 0)`
  - Áp dụng biên thế kỷ: **`1900`** và **`2100`** **KHÔNG** phải năm nhuận (tháng 2 chỉ có `28` ngày); **`2000`** là năm nhuận (`29` ngày).
- **Validate nghiêm ngặt (No Silent Normalization):**
  - Mọi ngày không nguyên, `NaN`, hoặc không tồn tại trên lịch Gregorian (như `2026-02-31`, `2025-02-29`, `1900-02-29`, `2100-02-29`, `2026-04-31`, tháng `0` hoặc `13`) phải trả lỗi `{ ok: false, code: "INVALID_DATE", ... }`.
  - Tuyệt đối **không** tự động nắn ngày sai sang tháng tiếp theo (ví dụ không bao giờ đổi `31/02` thành `03/03`).

### 2.3 Quy ước Múi giờ `Asia/Ho_Chi_Minh` (`UTC+7`) & Giờ Hiện tại
1. **Chuẩn pháp lý múi giờ Việt Nam hiện đại:** `Asia/Ho_Chi_Minh`, cố định **`UTC+7`** (`105° Đông`), **không áp dụng giờ mùa hè (DST)** (căn cứ Quyết định `121-CP` ngày `08/08/1967` và Quyết định `134/2002/QĐ-TTg` ngày `14/10/2002`).
2. **Tách biệt Clock Adapter khỏi Calendar Engine:**
   - `packages/calendar-engine` **không** được gọi `Date.now()`, `new Date()`, hoặc đọc `process.env.TZ`.
   - `Server Clock Adapter` tại `apps/web/src/server/calendar/` là thành phần duy nhất đọc thời gian hệ thống hiện tại, định dạng sang múi giờ IANA `Asia/Ho_Chi_Minh`, trích xuất `{ year, month, day }` theo mốc `00:00:00`–`23:59:59 UTC+7`, rồi truyền `SolarDate` vào Engine.
   - Người dùng mở `/` hoặc gọi `GET /api/v1/calendar/today` từ bất kỳ múi giờ nào (vd: `UTC-8`, `UTC+0`, `UTC+9`) đều nhận cùng một ngày "Hôm nay" theo giờ Việt Nam (`TC-001`).
3. **Chuyển ngày qua nửa đêm (`00:00:00 Asia/Ho_Chi_Minh`):**
   - Mốc sang ngày mới là `00:00:00 UTC+7`.
   - Trang chủ `/` và endpoint `/today` không được cache vượt quá `23:59:59 UTC+7`; chi tiết TTL và đồng bộ client (refresh/focus/visibility) được đặc tả trong `S13` (`render-cache.md`).
4. **Quy ước tuần:** Tuần bắt đầu từ **Thứ Hai** (`1 = Thứ Hai`, `2 = Thứ Ba`, `3 = Thứ Tư`, `4 = Thứ Năm`, `5 = Thứ Sáu`, `6 = Thứ Bảy`, `7 = Chủ nhật`), áp dụng thống nhất cho lưới lịch tháng (`SCR-03`), lịch năm (`SCR-04`) và mini-grid trang chủ (`SCR-01`).

### 2.4 Xử lý Biên Lịch sử Múi giờ Việt Nam (`1900–1975`) *(Trạng thái: `Proposed`)*
- **Thực tế lịch sử đã khảo sát tại `S01`:**
  - Giai đoạn `01/01/1960` – `04/1975`: Miền Nam (VNCH) áp dụng `UTC+8`, trong khi miền Bắc áp dụng `UTC+7` (chuẩn hóa `121-CP` từ `01/01/1968`).
  - Từ `13/06/1975` đến nay: Thống nhất `UTC+7` trên toàn quốc.
  - Trước `1960`: Có nhiều đợt điều chỉnh giờ hành chính thời kỳ Đông Dương.
- **Đề xuất quy ước trong MVP (`ADR-005`):**
  - Áp dụng **hồi tố thống nhất chuẩn `UTC+7` (`105° Đông`)** cho toàn bộ dải năm được công bố, không tách lịch hai miền Bắc/Nam giai đoạn `1960–1975` để bảo đảm một đường dẫn `/lich-ngay/YYYY-MM-DD` duy nhất và nhất quán với thông lệ lịch vạn niên hiện đại.
  - Bắt buộc hiển thị ghi chú minh bạch trên trang `/gioi-thieu` (`SCR-07`) nêu rõ: các ngày trước `13/06/1975` được tính quy chiếu theo chuẩn múi giờ hiện đại `UTC+7`; tại một số thời điểm Sóc sát `23:00–23:59 UTC+7`, lịch phát hành thực tế ở miền Nam giai đoạn `1960–1975` có thể lệch `1` ngày so với bảng tính `UTC+7`.

---

## 3. Phạm vi Năm Phát hành Đề xuất & Quy tắc Xử lý Biên Lịch Âm – Dương

### 3.1 Phạm vi Phát hành Đề xuất dựa trên Dữ liệu Đối chiếu (`Proposed` — Chờ duyệt tại `S15`/`G02`)
1. **Không tuyên bố `1900–2100` đã đúng:** Theo nguyên tắc `A01` và `ADR-006`, mọi con số năm dưới đây là **dải mục tiêu / đề xuất thiết kế**, **chưa được phép gắn nhãn đã kiểm chứng** trước khi hoàn tất `C03`–`C05` & `Q01`.
2. **Đề xuất phạm vi phát hành MVP dựa trên nguồn dữ liệu (`S01`):**
   - **Đề xuất ưu tiên — Phương án A (`1901–2100` dương lịch, `200` năm):**
     - `minSolarYear = 1901`, `maxSolarYear = 2100`.
     - **Lý do dữ liệu:** Toàn bộ `200` năm `1901–2100` được bao phủ đồng thời bởi **hai nguồn độc lập tự động hóa được** là bảng Sóc NASA/Fred Espenak (`1900–2100`, `UT`) và bảng Hong Kong Observatory Open Data (`1901–2100`, `UTC+8`), kết hợp kiểm tra thủ công các mốc sai khác Việt – Trung và lịch sử từ *Hoàng Xuân Hãn* & *Lê Thành Lân*.
   - **Phương án thay thế B (`1900–2100`, `201` năm):** Chỉ chọn nếu Chủ dự án duyệt bổ sung kiểm chứng thủ công đầy đủ toàn bộ các tháng âm năm `1900` bằng bảng NASA Sóc `UT + 7h` và tài liệu *Lê Thành Lân* (vì HKO thiếu năm `1900`).
   - **Phương án thay thế C (`1976–2100`, `125` năm):** Chỉ chọn nếu Chủ dự án muốn dải phát hành nằm hoàn toàn sau mốc thống nhất pháp lý `UTC+7` (`13/06/1975`) và không dùng quy ước hồi tố `UTC+7`.
   - **Cơ chế an toàn khi kiểm chứng (`C03`–`Q01`):** Nếu bất kỳ vùng năm biên nào gặp sai lệch chưa khắc phục kịp trước release, thu hẹp `[minSolarYear, maxSolarYear]` về đúng tập con liên tục đã pass 100% fixture.

### 3.2 Quy tắc Xử lý Lunar Year Lệch Biên (`Solar-Bounded Support + Astronomical Buffer`)
Vì Tết Nguyên Đán không trùng ngày `01/01` dương lịch, một năm dương lịch hợp lệ luôn giao với **hai năm âm lịch** ở hai đầu biên:

| Tình huống biên | Ví dụ khái quát *(theo `minSolarYear`, `maxSolarYear`)* | Quy tắc xử lý bắt buộc của Engine & API |
|---|---|---|
| **Biên dưới — Dương → Âm** | Các ngày từ `minSolarYear-01-01` đến trước Giao thừa Tết năm `minSolarYear` | **Hợp lệ.** Kết quả trả về `LunarDate` có `lunar.year = minSolarYear - 1` (tháng `11`, `12`, hoặc `11`/`12` nhuận nếu năm âm `minSolarYear - 1` có). Engine phải có **vùng đệm thiên văn nội bộ tối thiểu `minSolarYear - 2`**. |
| **Biên dưới — Âm → Dương** | Người dùng nhập `lunar.year = minSolarYear - 1` | **Kiểm tra hai bước:** (1) Cho phép `lunar.year ∈ [minSolarYear - 1 .. maxSolarYear]` ở bước validate cấu trúc tháng/ngày âm; (2) Tính `solarDate`; nếu `solarDate >= minSolarYear-01-01` → **trả thành công**; nếu `solarDate < minSolarYear-01-01` → **trả lỗi `OUT_OF_SUPPORTED_RANGE`**. |
| **Biên trên — Dương → Âm** | Ngày `maxSolarYear-12-31` | **Hợp lệ.** Thường rơi vào tháng `11` hoặc tháng `12` năm âm `maxSolarYear`. Engine phải có **vùng đệm thiên văn nội bộ đến `maxSolarYear + 2`** để xác định chính xác tháng Đông chí và tính chất nhuận/đủ-thiếu của các tháng cuối năm âm `maxSolarYear`. |
| **Biên trên — Âm → Dương** | Các ngày cuối tháng Chạp năm âm `maxSolarYear` rơi vào tháng `01`/`02` năm dương `maxSolarYear + 1` | **Chặn kết quả vượt biên dương:** Sau khi tính ra `solarDate` thuộc `maxSolarYear + 1`, Engine **bắt buộc trả `{ ok: false, code: "OUT_OF_SUPPORTED_RANGE" }`** với thông báo rõ phạm vi dương lịch hỗ trợ `[minSolarYear, maxSolarYear]`. Tuyệt đối không trả ngày dương thuộc `maxSolarYear + 1` chưa được kiểm chứng. |
| **Điều hướng UI (`SCR-02`, `SCR-03`, `SCR-04`)** | Đứng tại `minSolarYear-01-01` hoặc `maxSolarYear-12-31` | Nút `Ngày trước` tại `minSolarYear-01-01`, `Ngày sau` tại `maxSolarYear-12-31` và các ô tháng liền kề vượt biên phải ở trạng thái `disabled`, không tạo link sang năm ngoài phạm vi. |
| **Lựa chọn tháng âm (`getLunarMonthOptions`)** | Gọi với `lunarYear = minSolarYear - 1` hoặc `maxSolarYear` | Cho phép `lunarYear ∈ [minSolarYear - 1 .. maxSolarYear]`; mỗi phần tử tháng trả thêm chỉ báo phạm vi (`full-in-range` / `partial-in-range` / `out-of-range`) để UI `SCR-05` giải thích minh bạch thay vì gây lỗi bất ngờ. |

---

## 4. Phương pháp Tính Âm lịch Việt Nam & Quy tắc Tháng Nhuận (`Proposed`)

### 4.1 Phương pháp Đã Chọn & Nguyên nhân (`ADR-007`)
- **Phương pháp:** **Hybrid — Clean-room Pure TypeScript Calendar Engine + Đối chiếu Độc lập 3 Lớp**.
- **Nhân thiên văn đề xuất (`Phương án 4B`):** Sử dụng thư viện **`astronomy-engine`** (v`2.1.19`, giấy phép **MIT**) qua một internal adapter (`AstronomyProvider`) để tính thời điểm Sóc (pha Trăng `0°`) và kinh độ hoàng đạo Mặt Trời (tính Đông chí `270°` và 12 Trung khí); toàn bộ tầng quy tắc lịch Việt Nam viết mới **clean-room bằng Pure TypeScript**. *(Phương án dự phòng `4A`: tự cài đặt 100% công thức Jean Meeus + $\Delta T$ nếu Chủ dự án yêu cầu 0 dependency).*
- **Nguyên nhân lựa chọn:**
  1. **An toàn pháp lý & license:** Loại trừ rủi ro bản quyền phi thương mại của `amlich-hnd.js` (TS. Hồ Ngọc Đức), thiếu `LICENSE` (`vanng822/amlich`) hoặc thiếu provenance repo (`@forvn/vn-lunar-calendar`).
  2. **Đúng quy ước múi giờ Việt Nam (`UTC+7`):** Loại trừ hoàn toàn `lunar-typescript` (dùng `UTC+8` Trung Quốc, lệch lịch sử ở Tết 1985 và Tết 2007 đã chứng minh ở `S01`).
  3. **Độ chính xác thiên văn & tách kiến trúc:** `astronomy-engine` dùng mô hình VSOP87 và tích hợp sẵn hiệu chỉnh $\Delta T$, giảm sai số thời điểm Sóc quanh cửa sổ nhạy cảm `23:55–00:05 UTC+7`; tách `DATA-CORE` khỏi `DATA-CULT` (`FR-07` Gate).
  4. **Kiểm chứng độc lập:** Không dựa vào round-trip để tự khẳng định đúng; kết quả Engine phải đối chiếu với nguồn thiên văn NASA (`UT`), HKO (`1901–2100`, `UTC+8`) và tài liệu lịch pháp Việt Nam.

### 4.2 Quy tắc Chuyển đổi Âm lịch Việt Nam & Tháng Nhuận
1. **Xác định ngày mùng 1 âm lịch (Ngày Sóc):**
   - Tìm thời điểm Sóc thiên văn (`New Moon`, hiệu kinh độ hoàng đạo Mặt Trăng – Mặt Trời $= 0^\circ$) bằng thời gian quốc tế (`UT`).
   - Cộng chính xác **`+7 giờ`** để quy đổi về `UTC+7` (`Asia/Ho_Chi_Minh`) và lấy phần ngày dân dụng `(Y, M, D)` theo lịch Gregorian.
   - Ngày dân dụng chứa thời điểm Sóc là **ngày mùng 1** của tháng âm tương ứng. Số ngày của tháng âm đó bằng hiệu số ngày dân dụng từ ngày Sóc này đến ngày trước ngày Sóc kế tiếp (`29` ngày = tháng thiếu, `30` ngày = tháng đủ).
2. **Xác định tháng 11 âm lịch & năm nhuận:**
   - Tính thời điểm các điểm **Trung khí** (kinh độ Mặt Trời $\lambda_\odot \in \{0^\circ, 30^\circ, 60^\circ, \dots, 330^\circ\}$) và quy đổi sang ngày dân dụng **`UTC+7`**.
   - **Tháng chứa điểm Đông chí** ($\lambda_\odot = 270^\circ$ theo `UTC+7`) luôn là **tháng 11 âm lịch** (tháng Tý).
   - Xét chuỗi các tháng âm nằm giữa tháng 11 năm nay và tháng 11 năm sau (tức hai kỳ Đông chí liên tiếp):
     - Nếu có **`12` tháng**: Năm không nhuận; đánh số liên tiếp `11, 12, 1, 2, ..., 10` với `isLeapMonth = false`.
     - Nếu có **`13` tháng**: Năm có **tháng nhuận**; tháng **đầu tiên** sau tháng 11 **không chứa bất kỳ Trung khí nào** (trong khoảng từ ngày Sóc đầu tháng đến trước ngày Sóc tháng kế theo ngày dân dụng `UTC+7`) được xác định là **tháng nhuận**, mang **cùng số tháng với tháng liền trước** và gắn **`isLeapMonth = true`**.
   - **Chú ý ca biên đặc biệt cần kiểm chứng (`C03`):** Các năm có tháng không chứa Trung khí phân bố phức tạp như chu kỳ **`2033–2034`** (theo `S01`, có tháng 11 âm lịch nhuận kéo dài `22/12/2033`–`19/01/2034` dương lịch) phải được đưa vào golden fixture để kiểm chứng logic chọn "tháng đầu tiên không chứa Trung khí sau tháng 11 chứa Đông chí".
3. **Quy tắc biểu diễn dữ liệu tháng nhuận:**
   - Luôn dùng `{ month: 1..12, isLeapMonth: boolean }`.
   - **Cấm tuyệt đối** biểu diễn tháng nhuận bằng `month = 13` hoặc chuỗi ghép thiếu cấu trúc ở tầng domain.
   - Nhập ngày `30` cho tháng chỉ có `29` ngày phải trả `INVALID_LUNAR_DAY`; chọn `isLeapMonth = true` cho tháng/năm không có tháng nhuận đó phải trả `INVALID_LEAP_MONTH`.

---

## 5. Nguồn Dữ liệu, License & Provenance Manifest (`S01`–`S02`)

| ID Nguồn (dự kiến) | Tên nguồn & Tác giả / Cơ quan | Link / Tài liệu gốc | Ngày kiểm tra | License / Điều khoản sử dụng | Vai trò trong Lịch Việt |
|---|---|---|---|---|---|
| `src-astronomy-engine` | **`astronomy-engine`** v`2.1.19` (Don Cross / `cosinekitty`) | `https://github.com/cosinekitty/astronomy` · `https://www.npmjs.com/package/astronomy-engine` | `2026-12-17` | **MIT License** (cho phép thương mại & sử dụng tự do, giữ bản quyền) | Đề xuất làm nhân tính Sóc & kinh độ Mặt Trời trong `packages/calendar-engine` (`ADR-007`) |
| `src-nasa-phases` | **NASA / Fred Espenak** — *Six Millennium Catalog of Phases of the Moon* | `https://astropixels.com/ephemeris/phasescat/phasescat.html` | `2026-12-17` | **Miễn phí tái sử dụng** (*Permission freely granted with acknowledgment*) | Oracle thiên văn Lớp 1: kiểm chứng mọi thời điểm Sóc `UT + 7h` trong `1900–2100` |
| `src-hko-calendar` | **Hong Kong Observatory (HKO)** — *Gregorian-Lunar Calendar Conversion Table (1901–2100)* | `https://www.hko.gov.hk/en/gmt/gmt.htm` (`DATA.GOV.HK`) | `2026-12-17` | **HKSARG Open Data Terms** (miễn phí tra cứu/đối chiếu, không bán lại raw data) | Oracle đối chiếu chéo Lớp 2 (`UTC+8`, `1901–2100`), phát hiện mọi tháng nhạy cảm lệch múi giờ |
| `src-vn-laws-tz` | **Văn bản Nhà nước CHXHCN Việt Nam:** `121-CP` (`1967`), `134/2002/QĐ-TTg` (`2002`) | `chinhphu.vn` / Thư viện Pháp luật | `2026-12-17` | Văn bản quy phạm pháp luật công khai | Căn cứ pháp lý chuẩn múi giờ `UTC+7` (`105° Đông`) |
| `src-hoang-xuan-han` | **GS. Hoàng Xuân Hãn** — *Lịch và lịch Việt Nam* (`1982`) | Chuyên khảo khoa học | `2026-12-17` | Bản quyền tác giả/NXB *(chỉ trích dẫn tham khảo quy tắc, không sao chép toàn văn)* | Chuẩn quy tắc lịch pháp Việt Nam (Sóc, Đông chí, tháng nhuận) |
| `src-le-thanh-lan` | **PGS.TS. Lê Thành Lân** — *Lịch hai mươi mốt thế kỷ (0001–2100)* | Ấn phẩm NXB / Viện Nghiên cứu Hán Nôm | `2026-12-17` | Bản quyền xuất bản *(chỉ tra cứu đối chiếu các mốc fixture, không sao chép nguyên bảng)* | Oracle đối chiếu thủ công Lớp 2/3 cho lịch sử Việt Nam (`1900`, `1968`, `1975`, `1985`, `2007`, v.v.) |

---

## 6. Ranh giới với Dữ liệu Văn hóa (`FR-07` — `S04`) và Ngày lễ (`FR-06` — `S05`)

Để giữ đúng tách biệt kiến trúc và không vi phạm Gate `FR-07`:
1. **Can Chi, Tiết khí chi tiết, 12 Giờ Hoàng đạo/Hắc đạo (`FR-07` — `DATA-CULT`):**
   - Toàn bộ quy ước chi tiết (chuyển Can Chi năm theo Tết Âm hay Lập Xuân; Can Chi tháng theo tháng âm hay tiết khí; mô hình thời điểm chuyển tiết khí `UTC+7`; xử lý giờ Tý `23:00–01:00` cắt qua nửa đêm theo `HourRange`; nguồn & fixture độc lập) sẽ được đặc tả tại **`S04`** (`docs/design/cultural-rules.md` & `docs/adr/ADR-008.md`).
   - Theo `ADR-016` (`Accepted` tại `A04`), trước khi từng thành phần đạt đủ 4 điều kiện Gate tại `S04`/`G02`/`C07`–`C09`, Engine bắt buộc trả `{ status: "unavailable", reason }` và **không** được dùng dữ liệu giả hay trộn quy ước trong cùng `rulesVersion`.
2. **Ngày lễ & Lịch nghỉ (`FR-06` — `DATA-REF`):**
   - Sẽ được đặc tả chi tiết tại **`S05`** (`docs/design/holiday-rules.md` & `docs/adr/ADR-014.md`).
   - Bắt buộc phân tách 3 nhóm (`public-holiday`, `commemoration`, `tradition`); ngày lễ âm quy đổi qua cùng `packages/calendar-engine` với chính sách tháng nhuận mặc định `regular-only` (trừ khi nguồn văn hóa được duyệt quy định khác); **không** suy đoán ngày nghỉ bù nếu thiếu văn bản chính thức theo năm.

---

## 7. Kế hoạch Fixture Độc lập & Quy trình Sửa lỗi Dữ liệu (`C03`–`C05`, `Q01`)

### 7.1 Danh mục Ca Kiểm thử Bắt buộc cho Bộ Fixture Độc lập (`C03`)
*(Bộ fixture có `expected` thực tế và `sourceIds` sẽ được thu thập/kiểm chứng độc lập tại `S03`/`C03`; tại `S02` quy định các nhóm bắt buộc phải phủ, **không** tự bịa expected result trước khi đối chiếu nguồn):*
1. **Nhóm Gregorian & Range Boundary:** `1900-02-29` (`INVALID_DATE`), `2000-02-29` (valid), `2100-02-29` (`INVALID_DATE`), `2026-02-31` (`INVALID_DATE`), `minSolarYear-01-01` (`solarToLunar` trả năm âm `minSolarYear - 1`), `maxSolarYear-12-31`, và `lunarToSolar` ở cuối năm âm `maxSolarYear` vượt sang `maxSolarYear + 1` (`OUT_OF_SUPPORTED_RANGE`).
2. **Nhóm Khác biệt Việt Nam (`UTC+7`) vs Trung Quốc (`UTC+8`):** Tất cả các năm/tháng phát hiện lệch giờ Sóc/Trung khí trong cửa sổ `23:00–23:59 UTC+7` từ đối chiếu Lớp 1 + Lớp 2 (trong đó có mốc **Tết 1985** VN `21/01/1985` vs TQ `20/02/1985` và **Tết 2007** VN `17/02/2007` vs TQ `18/02/2007` đã ghi nhận tại `S01`).
3. **Nhóm Điểm Sóc Sát Nửa Đêm (`23:55–00:05 UTC+7`):** Toàn bộ các ngày Sóc nhạy cảm $\Delta T$ được trích xuất từ bảng NASA trong dải năm công bố.
4. **Nhóm Tháng Nhuận & Độ dài Tháng:** Tháng nhuận phân bố đầu/giữa/cuối năm (đặc biệt chu kỳ **`2033–2034`** nhuận tháng 11 `22/12/2033`–`19/01/2034`), phân biệt `isLeapMonth: false` vs `true`, tháng 29 vs 30 ngày (`INVALID_LUNAR_DAY` khi nhập ngày 30 ở tháng thiếu).
5. **Nhóm Mốc Lịch sử (`1967–1968`, `1975`):** Kiểm tra nhất quán theo quy ước hồi tố `UTC+7` đã chọn và ghi chú sai khác lịch sử (nếu dải phát hành bao gồm trước `1976`).

### 7.2 Quy trình Sửa lỗi Dữ liệu Lịch (`ADR-016` §3)
Mỗi khi phát hiện sai lệch dữ liệu lịch hoặc cập nhật bảng quy tắc chính thức:
1. Ghi nhận issue kèm bằng chứng từ nguồn đối chiếu độc lập (`NASA`, *Lê Thành Lân*, công văn Nhà nước).
2. Bổ sung **regression fixture** (có `sourceIds` và `expected`) vào bộ test trước khi sửa code/data.
3. Phát hành **`rulesVersion` mới** (tăng version + cập nhật changelog + cập nhật checksum/provenance).
4. Chạy lại toàn bộ test suite (`C01`–`C12` + `Q01`) đạt 100% pass.
5. Invalidate cache Next.js/CDN gắn với `rulesVersion` cũ theo cơ chế sẽ chốt tại `S13`.

---

## 8. Danh sách Quyết định Cần Chủ Dự án Duyệt (Tóm tắt từ `ADR-005-006-007`)

| Hạng mục | Trạng thái hiện tại | Nội dung cần Chủ dự án xác nhận tại `S15` / `G02` |
|---|---|---|
| **Dải năm phát hành MVP (`ADR-006`)** | `Proposed` / `TBD` | Chọn **`1901–2100`** (khớp đủ 2 nguồn tự động NASA + HKO), hay **`1900–2100`** (bổ sung đối chiếu thủ công năm `1900`), hay **`1976–2100`** (sau thống nhất `UTC+7`). |
| **Múi giờ lịch sử trước `1975` (`ADR-005`)** | `Proposed` | Đồng ý áp dụng **hồi tố `UTC+7`** thống nhất kèm ghi chú minh bạch trên `/gioi-thieu`, hay thu hẹp dải phát hành về `1976–2100`. |
| **Xử lý `lunar year` lệch biên (`ADR-006`)** | `Proposed` | Đồng ý mô hình **Solar-Bounded `[minSolarYear-01-01 .. maxSolarYear-12-31]` + Buffer nội bộ `±2` năm âm** (`lunarToSolar` ra ngoài biên dương trả `OUT_OF_SUPPORTED_RANGE`). |
| **Nhân thiên văn trong Hybrid (`ADR-007`)** | `Proposed` | Chọn **`astronomy-engine` (`MIT`, VSOP87)** qua port nội bộ (`4B`), hay tự viết **100% Meeus + $\Delta T$** zero dependency (`4A`). |
| **Khóa công bố chính thức (`G02` & `Q01`)** | `Blocked until C03–C05` | Chỉ công bố `verifiedSolarRange` ra production sau khi bộ kiểm chứng độc lập 3 lớp pass 100%. |
