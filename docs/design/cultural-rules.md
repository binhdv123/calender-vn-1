# Đặc tả Quy tắc Can Chi, Tiết khí & Giờ Hoàng đạo (`FR-07`) — Lịch Việt

- **Task ID:** `S04`
- **Ngày lập:** `2026-12-17`
- **Trạng thái:** **`Proposed` / Chờ Review & Quyết định Chủ dự án tại `S15` / `G02`**
  - **Trạng thái vận hành mặc định hiện tại của `FR-07`:** **`unavailable`** (theo `ADR-016` đã được Chủ dự án duyệt tại `A04`: mọi thành phần con của `FR-07` chỉ chuyển sang `verified` khi đạt đủ **4 điều kiện Gate**: quy ước xác định + nguồn/license hợp lệ + bộ fixture độc lập pass 100% tại `C07`–`C09` + Chủ dự án phê duyệt tại `S15`/`G02`).
- **Tài liệu tham chiếu:**
  - [MASTER_DESIGN.md](../MASTER_DESIGN.md) (v1.2, §2 `FR-07`, §5.3, §5.6, §15.1, §18–§19)
  - [00-product-brief.md](../00-product-brief.md) (`A01` — `FR-07` là `P0*` có điều kiện; *việc nên làm / kiêng kỵ* chuyển sang `P1` / `X01`)
  - [traceability.md](../requirements/traceability.md) (`A03` — `DATA-CULT`, `AC-07`, `TC-012`)
  - [ADR-001-002-016.md](../adr/ADR-001-002-016.md) (`A04` — `ADR-016` Phương án A `Accepted`)
  - [lunar-calendar-sources.md](../research/lunar-calendar-sources.md) (`S01` — `DONE`)
  - [03-calendar-rules.md](../03-calendar-rules.md) & [ADR-005-006-007.md](../adr/ADR-005-006-007.md) (`S02` — `DONE`)
  - [calendar-engine.md](./calendar-engine.md) & [fixture-manifest.md](../research/fixture-manifest.md) (`S03` — `DONE`)
  - [ADR-008.md](../adr/ADR-008.md) *(đồng đầu ra của `S04`)*

---

## 1. Phạm vi `FR-07`, Phân tầng Dữ liệu & Versioning

### 1.1 Phân tách 3 Mức Độ Tin cậy trong `FR-07`
Để tuân thủ nguyên tắc minh bạch giữa dữ liệu thiên văn học thuật, quy ước lịch pháp và văn hóa dân gian ([MASTER_DESIGN.md](../MASTER_DESIGN.md) §1.1, §20; [ADR-016](../adr/ADR-001-002-016.md)), ba thành phần của `FR-07` được phân tách rành mạch dù đều nằm trong vỏ bọc `CulturalInfo<T>`:

| Thành phần | Module (`S03`) | Bản chất dữ liệu | Có phụ thuộc trường phái không? | Phạm vi MVP (`A01` / `A04`) |
|---|---|---|---|---|
| **24 Tiết khí** (`solarTerm`) | `solar-terms` | **Thiên văn xác minh được** (kinh độ hoàng đạo Mặt Trời bội số `15°` quy đổi sang `Asia/Ho_Chi_Minh`, `UTC+7`) | **Không** (chỉ phụ thuộc múi giờ `UTC+7` đã `Accepted`) | `P0*` (có điều kiện Gate) |
| **Can Chi Năm / Tháng / Ngày** (`canChi`) | `can-chi` | **Quy ước lịch pháp truyền thống** (Lục Thập Hoa Giáp) | **Có** (chuyển năm/tháng theo Âm lịch/Tết vs Lập Xuân/Tiết khí) — **cấm trộn quy ước** | `P0*` (có điều kiện Gate) |
| **12 Giờ Hoàng đạo / Hắc đạo** (`auspiciousHours`) | `culture` | **Văn hóa dân gian tham khảo** (`DATA-CULT`) | **Có** (cách tính Dạ Tý `23:00–24:00` qua nửa đêm & nguồn sách cổ truyền) | `P0*` (có điều kiện Gate) |
| *Việc nên làm / kiêng kỵ* | — | Nội dung dân gian mở rộng | Đã loại khỏi MVP sang **`P1` (`FR-08` / `X01`)** theo `A01` | **Out-of-Scope MVP** |

### 1.2 Hợp đồng Phiên bản & Cấu hình Bật/Tắt Độc lập
Kế thừa `RuleSnapshot.culturalConfig` từ [calendar-engine.md §5.1](./calendar-engine.md):
- `rulesVersion`: tăng version mỗi khi thay đổi bất kỳ quy ước, bảng nguồn hoặc dữ liệu `FR-07` (ví dụ: `vn-cal-2026.1-cult.1`).
- Mỗi thành phần con có cờ kích hoạt độc lập trong `RuleSnapshot.culturalConfig`:
  - `solarTermEnabled: boolean`
  - `canChiEnabled: boolean`
  - `auspiciousHoursEnabled: boolean`
  - `conventionId`: định danh duy nhất cho bộ quy ước Can Chi & Giờ Hoàng đạo đang áp dụng trong `rulesVersion` đó (xem §2.4 và §4.3).
  - `sourceIds: readonly string[]`: bắt buộc khác rỗng và mọi phần tử phải tồn tại trong `RuleSnapshot.sources`.
- **Nguyên tắc An toàn (`ADR-016`):** Nếu cờ của thành phần nào là `false`, hoặc thiếu `sourceIds` hợp lệ, hoặc thiếu `conventionId` (với `canChi`/`auspiciousHours`), Engine trả `{ status: "unavailable", reason: "..." }` cho **riêng thành phần đó**, tuyệt đối không sinh dữ liệu giả và không làm lỗi `DATA-CORE` (`solar`, `lunar`, `weekday`).

---

## 2. Đặc tả Can Chi (`can-chi` Module)

### 2.1 Bảng Gốc 10 Thiên Can & 12 Địa Chi
Thứ tự chỉ số cố định (`0`-based) dùng thống nhất trong toàn bộ Engine:

- **10 Thiên Can (`CAN`, index `0..9`):**
  `0: Giáp`, `1: Ất`, `2: Bính`, `3: Đinh`, `4: Mậu`, `5: Kỷ`, `6: Canh`, `7: Tân`, `8: Nhâm`, `9: Quý`
- **12 Địa Chi (`CHI`, index `0..11`):**
  `0: Tý`, `1: Sửu`, `2: Dần`, `3: Mão`, `4: Thìn`, `5: Tỵ`, `6: Ngọ`, `7: Mùi`, `8: Thân`, `9: Dậu`, `10: Tuất`, `11: Hợi`
- **Chu kỳ Lục Thập Hoa Giáp (60 cặp Can-Chi):**
  Một cặp `(canIndex, chiIndex)` hợp lệ khi `canIndex % 2 === chiIndex % 2`, đánh số từ `0` (`Giáp Tý`) đến `59` (`Quý Hợi`). Chuỗi hiển thị tiếng Việt có dấu cách đơn: `"<Can> <Chi>"` (ví dụ: `"Giáp Tý"`, `"Bính Ngọ"`).

### 2.2 Quy tắc Can Chi Ngày (`canChi.day`) — Bất biến theo JDN
Can Chi ngày chạy theo chu kỳ **60 ngày liên tục**, không gián đoạn qua giao thừa, đầu tháng hay tháng nhuận:
- Đầu vào: Số nguyên **Julian Day Number (`jdn`)** của ngày dân dụng `SolarDate` (đã xác định theo `UTC+7` từ [calendar-engine.md §4.1](./calendar-engine.md)).
- Công thức toán học chuẩn:
  - `canIndex = ((jdn + 9) % 10 + 10) % 10`
  - `chiIndex = ((jdn + 1) % 12 + 12) % 12`
- **Quy ước đổi Can Chi ngày qua nửa đêm (`00:00:00 UTC+7`):**
  - Trong chuẩn Lịch Vạn Niên dân dụng web (`DayInfo` gắn với một `SolarDate` duy nhất), `canChi.day` chuyển đổi tại mốc **`00:00:00 Asia/Ho_Chi_Minh`**.
  - Không áp dụng tách "Dạ Tý (`23:00–24:00`) đổi Can Chi ngày sang ngày hôm sau" cho trường `canChi.day` ở mức ngày dương lịch (nếu người dùng chuyên sâu quan tâm Can Giờ Tý từ `23:00`, thông tin giải thích được ghi trong mục chú giải phương pháp trên `/gioi-thieu`).

### 2.3 Quy tắc Tính Can Năm & Ngũ Hổ Độn cho Tháng
Với một năm tham chiếu `Y_ref` (là `lunar.year` hoặc `solarTermYear` tùy quy ước đã chốt ở §2.4):
1. **Can Chi Năm:**
   - `yearCanIndex = ((Y_ref + 6) % 10 + 10) % 10`
   - `yearChiIndex = ((Y_ref + 8) % 12 + 12) % 12`
2. **Can Chi Tháng theo phép Ngũ Hổ Độn (tháng Giêng / tháng Dần khởi từ `chiIndex = 2`):**
   - `monthOffset = monthIndexFromDan` (`0` = tháng Giêng/Dần .. `11` = tháng Chạp/Sửu)
   - `monthCanIndex = ((yearCanIndex % 5) * 2 + 2 + monthOffset) % 10`
     - `Giáp (0)` hoặc `Kỷ (5)` → tháng Giêng là `Bính (2) Dần`
     - `Ất (1)` hoặc `Canh (6)` → tháng Giêng là `Mậu (4) Dần`
     - `Bính (2)` hoặc `Tân (7)` → tháng Giêng là `Canh (6) Dần`
     - `Đinh (3)` hoặc `Nhâm (8)` → tháng Giêng là `Nhâm (8) Dần`
     - `Mậu (4)` hoặc `Quý (9)` → tháng Giêng là `Giáp (0) Dần`
   - `monthChiIndex = (2 + monthOffset) % 12`

### 2.4 Hai Hệ Quy ước Chuyển Năm & Tháng (Cấm Trộn Quy ước — Chờ Chủ Dự án Chốt)
Trong thực tế lịch pháp Việt Nam, hai hệ quy ước cùng tồn tại trong các tài liệu tham khảo uy tín. Theo `MASTER_DESIGN.md` (§3 `FR-07`) và `ADR-016`, Engine **tuyệt đối không được trộn lẫn** hai hệ trong cùng một kết quả; chỉ chọn **1 hệ duy nhất** cho mỗi `conventionId`:

| Thuộc tính | Hệ A *(Đề xuất ưu tiên cho Lịch Vạn Niên đại chúng)* — `vn-canchi-tet-lunar-v1` | Hệ B *(Hệ Lập Xuân / Tiết khí cổ điển)* — `vn-canchi-tietkhi-v1` |
|---|---|---|
| **Mốc chuyển Can Chi Năm** | Tại **`00:00:00 UTC+7` ngày Mùng 1 Tết Nguyên Đán** (`Y_ref = lunar.year`). Khớp cách gọi năm âm lịch phổ thông của người Việt. | Tại **thời điểm giao tiết Lập Xuân** ($\lambda_\odot = 315^\circ$ theo `UTC+7`, thường rơi vào `03–05/02` dương lịch). |
| **Mốc chuyển Can Chi Tháng** | Theo **tháng Âm lịch (`lunar.month` `1..12`)**: tháng 1 âm là Dần, ..., tháng 12 âm là Sửu, áp dụng Ngũ Hổ Độn theo Can của `lunar.year`. | Theo **12 Tiết khí đầu tháng** (`315°` Lập Xuân → Dần, `345°` Kinh Trập → Mão, ..., `285°` Tiểu Hàn → Sửu), chuyển đúng tại thời điểm giao tiết (`UTC+7`). |
| **Xử lý Tháng nhuận (`isLeapMonth = true`)** | **Quy ước tường minh:** Tháng nhuận dùng **cùng Can Chi tháng** với tháng chính liền trước (ví dụ tháng 6 nhuận dùng Can Chi của tháng 6), và trên UI kèm nhãn tháng nhuận ở `LunarDate` (không tự tạo Can Chi mới). | **Không bị ảnh hưởng bởi tháng nhuận** vì Can Chi tháng bám 100% theo 12 Tiết khí Mặt Trời (nhưng tháng âm và tên tháng Can Chi sẽ lệch pha khi có tháng nhuận). |
| **Xử lý ngày giao tiết trong Hệ B** | Không áp dụng (chỉ đổi theo ngày `00:00` mùng 1 âm). | Ngày chứa thời điểm Lập Xuân hoặc Tiết đầu tháng phải định nghĩa rõ: trước `HH:mm` thuộc năm/tháng cũ, từ `HH:mm` thuộc năm/tháng mới — dễ gây khó hiểu cho DTO `CanChi` chỉ có 1 chuỗi/ngày nếu không bổ sung metadata chuyển tiếp. |
| **Ưu / Nhược điểm UX MVP** | **Nhất quán 100% với tên năm/tháng Âm lịch trên `DayHero`**, dễ hiểu với mọi nhóm persona tra cứu hằng ngày, không mâu thuẫn với câu chúc năm mới ngày Mùng 1 Tết. | Phù hợp với người xem Tử Vi / Bát Tự chuyên sâu (thuộc phạm vi mở rộng `P1+`), nhưng dễ gây nhầm lẫn với người dùng phổ thông vào khoảng giữa Tết và Lập Xuân. |

- **Đề xuất của `S04` (`D-S04-01` trong `ADR-008`):** Chọn **Hệ A (`vn-canchi-tet-lunar-v1`)** làm quy ước chuẩn cho `Lịch Việt` MVP (có giải thích rõ phương pháp và sự tồn tại của Hệ B trên trang `/gioi-thieu` `SCR-07`). Nếu Chủ dự án chọn **Hệ B**, cần bổ sung trường ghi chú thời điểm giao tiết trên `CanChi` và cập nhật bộ fixture `C07` theo Hệ B.

---

## 3. Đặc tả 24 Tiết khí (`solar-terms` Module)

### 3.1 Định nghĩa Thiên văn & Múi giờ Chuẩn
- **Bản chất:** 24 Tiết khí là 24 mốc chia đều đường Hoàng đạo (`360° / 24 = 15°` mỗi tiết khí), xác định theo **kinh độ hoàng đạo biểu kiến của Mặt Trời ($\lambda_\odot$)** tính bằng universal time (`UT`) thông qua `AstronomyProvider` (`astronomy-engine` MIT `SearchSunLongitude`, hoặc `Seasons` làm kiểm tra chéo cho 4 mốc `0°, 90°, 180°, 270°`), sau đó cộng chính xác **`+7 giờ`** (`420` phút) để quy đổi về **`Asia/Ho_Chi_Minh` (`+07:00`)**.
- **Tính nhất quán với `lunar` module (`S03`):**
  - Ngày dân dụng `UTC+7` chứa thời điểm giao tiết:
    `jdnUtc7 = Math.floor(jdUt + 7 / 24 + 0.5)`.
  - Mười hai điểm **Trung khí** ($\lambda_\odot$ là bội số `30°`, tức `termIndex` chẵn khi đếm từ Xuân phân `0°`) đồng thời là dữ liệu đầu vào cho thuật toán xác định Đông chí và tháng nhuận của tầng `lunar` ([03-calendar-rules.md §4.2](../03-calendar-rules.md)).

### 3.2 Danh mục Chuẩn Hóa 24 Tiết khí Tiếng Việt
*(Sắp xếp theo thứ tự kinh độ hoàng đạo $\lambda_\odot \in [0^\circ, 360^\circ)$ chuẩn thiên văn; ngày dương lịch chỉ mang tính ước lượng ngữ cảnh, ngày thực tế từng năm được tính chính xác từ `AstronomyProvider`.)*

| `termIndex` | Kinh độ $\lambda_\odot$ | Tên tiếng Việt chuẩn | Nhóm | Ngày dương lịch tham khảo (xấp xỉ) |
|---:|---:|---|---|---|
| `0` | `0°` | Xuân phân | Trung khí (Khí) | ~20–21/03 |
| `1` | `15°` | Thanh minh | Tiết khí (Tiết) | ~04–05/04 |
| `2` | `30°` | Cốc vũ | Trung khí (Khí) | ~19–21/04 |
| `3` | `45°` | Lập hạ | Tiết khí (Tiết) | ~05–06/05 |
| `4` | `60°` | Tiểu mãn | Trung khí (Khí) | ~20–22/05 |
| `5` | `75°` | Mang chủng | Tiết khí (Tiết) | ~05–06/06 |
| `6` | `90°` | Hạ chí | Trung khí (Khí) | ~21–22/06 |
| `7` | `105°` | Tiểu thử | Tiết khí (Tiết) | ~06–08/07 |
| `8` | `120°` | Đại thử | Trung khí (Khí) | ~22–23/07 |
| `9` | `135°` | Lập thu | Tiết khí (Tiết) | ~07–08/08 |
| `10` | `150°` | Xử thử | Trung khí (Khí) | ~22–24/08 |
| `11` | `165°` | Bạch lộ | Tiết khí (Tiết) | ~07–08/09 |
| `12` | `180°` | Thu phân | Trung khí (Khí) | ~22–24/09 |
| `13` | `195°` | Hàn lộ | Tiết khí (Tiết) | ~08–09/10 |
| `14` | `210°` | Sương giáng | Trung khí (Khí) | ~23–24/10 |
| `15` | `225°` | Lập đông | Tiết khí (Tiết) | ~07–08/11 |
| `16` | `240°` | Tiểu tuyết | Trung khí (Khí) | ~22–23/11 |
| `17` | `255°` | Đại tuyết | Tiết khí (Tiết) | ~06–08/12 |
| `18` | `270°` | Đông chí | Trung khí (Khí) | ~21–22/12 |
| `19` | `285°` | Tiểu hàn | Tiết khí (Tiết) | ~05–06/01 |
| `20` | `300°` | Đại hàn | Trung khí (Khí) | ~20–21/01 |
| `21` | `315°` | Lập xuân | Tiết khí (Tiết) | ~03–05/02 |
| `22` | `330°` | Vũ thủy | Trung khí (Khí) | ~18–20/02 |
| `23` | `345°` | Kinh trập | Tiết khí (Tiết) | ~05–06/03 |

### 3.3 Mô hình Thời điểm Giao tiết & Quy tắc Hiển thị (`SolarTermInfo`)
Theo yêu cầu của `MASTER_DESIGN.md` (§3 `FR-07`): *"Tiết khí có thể thay đổi vào thời điểm cụ thể trong một ngày; phải định nghĩa cách hiển thị 'tiết khí hiện tại' và 'ngày bắt đầu tiết khí' theo dữ liệu/múi giờ."*

Với một ngày dân dụng `D = { year, month, day }` (`00:00:00` đến `23:59:59 UTC+7`, có số ngày `jdn`):
1. **Truy vấn chuỗi sự kiện giao tiết:** Lấy tất cả thời điểm giao tiết trong khoảng `[D - 20 ngày .. D + 1 ngày]` (hoặc cache theo năm dương lịch `±1` năm để bao phủ trọn Tiểu Hàn đầu tháng 1 và Đông Chí cuối tháng 12).
2. **Xác định Trạng thái Ngày (`isTransitionDay`):**
   - **Trường hợp 1 — Ngày có chuyển tiết khí (`jdnUtc7(event) === jdn`):**
     - `isTransitionDay = true`
     - `name`: Tên của **tiết khí mới** bắt đầu trong ngày `D`.
     - `transitionAt`: Chuỗi ISO-8601 chuẩn múi giờ Việt Nam `"YYYY-MM-DDTHH:mm:ss+07:00"` (làm tròn xuống hoặc gần nhất tới phút theo cấu hình hiển thị `HH:mm`; giữ đủ `:ss` trong DTO để chuẩn ISO-8601).
     - `previousTermName` *(khuyến nghị bổ sung optional vào `SolarTermInfo`)*: Tên tiết khí có hiệu lực từ `00:00` đến trước thời điểm `transitionAt` trong ngày `D`.
     - *Quy ước hiển thị UI (`SCR-01`/`SCR-02`):* Hiển thị nhãn `"Bắt đầu tiết <name> lúc HH:mm (giờ VN)"` (và nếu có `previousTermName`, ghi chú `"Từ 00:00–HH:mm: <previousTermName>"`).
   - **Trường hợp 2 — Ngày bình thường giữa kỳ tiết khí (`jdnUtc7(event) !== jdn`):**
     - `isTransitionDay = false`
     - `name`: Tên của **tiết khí gần nhất đã bắt đầu trước ngày `D`** (tức `jdnUtc7(event) < jdn`).
     - `transitionAt`: `undefined` (hoặc có thể bổ sung `startedOn?: SolarDate` nếu UI cần hiển thị ngày bắt đầu tiết khí hiện tại, không làm thay đổi kiểu gốc của `S03`).
     - *Quy ước hiển thị UI:* Hiển thị `"Tiết khí hiện tại: <name>"`.
3. **Điểm biên nhạy cảm $\Delta T$ & Múi giờ:**
   - Mọi sự kiện giao tiết rơi vào cửa sổ **`23:55–00:05 UTC+7`** (nhạy cảm $\Delta T$) hoặc **`23:00–23:59 UTC+7`** (lệch ngày giữa VN `UTC+7` và HKO/TQ `UTC+8`) phải được trích xuất tự động vào fixture kiểm chứng `C08` để đối chiếu chéo với bảng **HKO 24 Solar Terms (`UTC+8` minus 1h)** và ấn phẩm *Lê Thành Lân*.

---

## 4. Đặc tả 12 Giờ Hoàng đạo / Hắc đạo & Xử lý Giờ Tý qua Nửa đêm (`culture` Module)

> **Tuyên bố Miễn trừ Bắt buộc (`ADR-016`):** Toàn bộ dữ liệu Giờ Hoàng đạo / Hắc đạo thuộc nhóm **văn hóa dân gian tham khảo (`DATA-CULT`)**, không phải kết luận khoa học hay cam kết kết quả. Mọi màn hình hiển thị mục này bắt buộc đi kèm nguyên văn:
> *"Thông tin ngày tốt, giờ tốt dựa trên quan niệm văn hóa dân gian, chỉ mang tính tham khảo."*

### 4.1 Mười Hai Canh Giờ Truyền thống theo Ngày Dân dụng (`UTC+7`)
Mỗi canh giờ tương ứng `2` tiếng đồng hồ (`120` phút) cố định theo giờ địa phương chuẩn `Asia/Ho_Chi_Minh` (`UTC+7`):

| Thứ tự | Địa Chi | Khoảng giờ cổ truyền | Ghi chú biên ngày dân dụng `[0 .. 1440)` phút |
|---|---|---|---|
| 1 | **Tý** | `23:00 – 01:00` | **Cắt qua nửa đêm (`00:00`)** → bắt buộc chia 2 segment trong ngày dân dụng |
| 2 | **Sửu** | `01:00 – 03:00` | `[60, 180)` |
| 3 | **Dần** | `03:00 – 05:00` | `[180, 300)` |
| 4 | **Mão** | `05:00 – 07:00` | `[300, 420)` |
| 5 | **Thìn** | `07:00 – 09:00` | `[420, 540)` |
| 6 | **Tỵ** | `09:00 – 11:00` | `[540, 660)` |
| 7 | **Ngọ** | `11:00 – 13:00` | `[660, 780)` |
| 8 | **Mùi** | `13:00 – 15:00` | `[780, 900)` |
| 9 | **Thân** | `15:00 – 17:00` | `[900, 1020)` |
| 10 | **Dậu** | `17:00 – 19:00` | `[1020, 1140)` |
| 11 | **Tuất** | `19:00 – 21:00` | `[1140, 1260)` |
| 12 | **Hợi** | `21:00 – 23:00` | `[1260, 1380)` |

### 4.2 Quy tắc 12 Thần Sát (6 Hoàng đạo / 6 Hắc đạo) theo Địa Chi Ngày
Theo quy tắc cổ truyền (*Hiệp Kỷ Biện Phương Thư* / *Ngọc Hạp Thông Thư* / Lịch Vạn Niên Việt Nam):
1. **Vòng 12 Thần cố định (từ offset `+0` đến `+11` theo chiều thuận Địa Chi):**
   - **Hoàng đạo (`type: "good"`, 6 cung):** `+0` *Thanh Long*, `+1` *Minh Đường*, `+4` *Kim Quỹ*, `+5` *Thiên Đức* (còn gọi *Bảo Quang*), `+7` *Ngọc Đường*, `+10` *Tư Mệnh*.
   - **Hắc đạo (`type: "other"`, 6 cung):** `+2` *Thiên Hình*, `+3` *Chu Tước*, `+6` *Bạch Hổ*, `+8` *Thiên Lao*, `+9` *Huyền Vũ*, `+11` *Câu Trần*.
2. **Điểm khởi *Thanh Long* (`+0`) theo Địa Chi Ngày (`dayChiIndex`):**

| Cặp Địa Chi Ngày | Cung khởi *Thanh Long* (`+0`) | 6 Giờ Hoàng đạo (`type: "good"`) | 6 Giờ Hắc đạo (`type: "other"`) |
|---|---|---|---|
| **Dần** (`2`) – **Thân** (`8`) | **Tý** (`0`) | Tý, Sửu, Thìn, Tỵ, Mùi, Tuất | Dần, Mão, Ngọ, Thân, Dậu, Hợi |
| **Mão** (`3`) – **Dậu** (`9`) | **Dần** (`2`) | Tý, Dần, Mão, Ngọ, Mùi, Dậu | Sửu, Thìn, Tỵ, Thân, Tuất, Hợi |
| **Thìn** (`4`) – **Tuất** (`10`) | **Thìn** (`4`) | Dần, Thìn, Tỵ, Thân, Dậu, Hợi | Tý, Sửu, Mão, Ngọ, Mùi, Tuất |
| **Tỵ** (`5`) – **Hợi** (`11`) | **Ngọ** (`6`) | Sửu, Thìn, Ngọ, Mùi, Tuất, Hợi | Tý, Dần, Mão, Tỵ, Thân, Dậu |
| **Tý** (`0`) – **Ngọ** (`6`) | **Thân** (`8`) | Tý, Sửu, Mão, Ngọ, Thân, Dậu | Dần, Thìn, Tỵ, Mùi, Tuất, Hợi |
| **Sửu** (`1`) – **Mùi** (`7`) | **Tuất** (`10`) | Dần, Mão, Tỵ, Thân, Tuất, Hợi | Tý, Sửu, Thìn, Ngọ, Mùi, Dậu |

### 4.3 Mô hình Chuẩn Xử lý Giờ Tý qua Nửa đêm (`HourRange[]`)
Tuân thủ `MASTER_DESIGN.md` (§5.3) và `calendar-engine.md` (`S03` §3.4):
- Mọi phần tử trong `auspiciousHours.value` là một `HourRange` thuộc **cùng ngày dân dụng `[0 .. 1440)` phút**, **tuyệt đối không** trả `endMinuteExclusive > 1440` (như `1500`) hoặc `startMinute >= endMinuteExclusive` (như `start: 1380, end: 60`).
- **Chia giờ Tý thành 2 segment liên kết nhóm (`13 segments/ngày`):**

```ts
export interface HourRange {
  readonly startMinute: number;        // 0..1439
  readonly endMinuteExclusive: number; // 1..1440
  readonly chiName: string;            // "Tý" .. "Hợi"
  readonly label: string;              // Vd: "Tý (00:00–01:00)", "Sửu (01:00–03:00)", ..., "Tý (23:00–24:00)"
  readonly type: "good" | "other";     // Hoàng đạo ("good") vs Hắc đạo ("other")
  readonly hourGroupKey?: string;      // "ty" cho cả 2 segment Tý đầu/cuối ngày; "suu".."hoi" cho các giờ khác
  readonly segmentRole?: "after-midnight" | "before-midnight" | "full";
}
```

- **Bất biến bắt buộc của mảng `13` phần tử `HourRange[]`:**
  1. `segments.length === 13`
  2. `segments[0].startMinute === 0` (`Tý 00:00–01:00`, `segmentRole: "after-midnight"`)
  3. `segments[12].endMinuteExclusive === 1440` (`Tý 23:00–24:00`, `segmentRole: "before-midnight"`)
  4. Với mọi `i ∈ [0..11]`: `segments[i].endMinuteExclusive === segments[i + 1].startMinute`
  5. Với mọi `i`: `0 <= segments[i].startMinute < segments[i].endMinuteExclusive <= 1440`
  6. Tổng thời lượng phủ kín chính xác `1440` phút (`24` giờ), không trùng lặp, không bỏ sót bất kỳ phút nào.

### 4.4 Lựa chọn Quy ước Phân loại Đoạn Giờ Tý `23:00–24:00` (`D-S04-02` — Chờ Chủ Dự án Chốt)
Vì giờ Tý `23:00–24:00` (`Dạ Tý`) là phần đầu của canh giờ nối sang `00:00–01:00` ngày hôm sau, có 2 phương án gán `type` (`"good" | "other"`):

| Phương án | Cách gán `type` cho `[0, 60)` (`00:00–01:00`) | Cách gán `type` cho `[1380, 1440)` (`23:00–24:00`) | Ưu điểm / Đánh đổi |
|---|---|---|---|
| **Phương án H1 *(Đề xuất ưu tiên)*** — *Civil-day Lookup (Đồng nhất theo ngày đang xem)* | Tra bảng của `dayChi(D)` | Tra bảng của **`dayChi(D)`** (cùng `type` với `00:00–01:00`, kèm chú thích: *"Giờ Tý nối từ 23:00 ngày hôm trước hoặc kéo dài sang 01:00 ngày hôm sau"*) | Khớp thói quen đọc bảng 6 giờ Hoàng đạo trên lịch vạn niên Việt Nam (cả ngày có đúng 6 cung Chi Hoàng đạo nhất quán, không làm người dùng bối rối khi thấy đầu ngày Tý tốt mà cuối ngày Tý xấu trên cùng 1 trang ngày). |
| **Phương án H2** — *Next-day Dạ Tý* | Tra bảng của `dayChi(D)` (`Tảo Tý` thuộc ngày `D`) | Tra bảng của **`dayChi(D + 1)`** (`Dạ Tý` tính sang ngày `D + 1`) | Sát với lý thuyết Can Giờ khởi ngày mới từ `23:00` trong mệnh lý cổ điển, nhưng làm 1 ngày có thể có `5` hoặc `7` segment/6 cung Hoàng đạo khác nhau giữa đầu ngày và cuối ngày. |

---

## 5. Nguồn Dữ liệu, License & Cơ chế `Unavailable` (`ADR-016`)

### 5.1 Bảng Nguồn Tham chiếu & Kiểm chứng (`RuleSource`)
*(Tất cả nguồn bên ngoài đã kiểm tra vào ngày `2026-12-17`; không sao chép nguyên văn sách xuất bản có bản quyền hay mã nguồn phi thương mại.)*

| `sourceId` | Tên nguồn / Tài liệu gốc | Link / Tham chiếu | Ngày kiểm tra | License / Điều khoản | Phạm vi áp dụng trong `FR-07` |
|---|---|---|---|---|---|
| `src-astronomy-engine` | **`astronomy-engine`** v`2.1.19` (Don Cross / `cosinekitty`) | `https://github.com/cosinekitty/astronomy` (`SearchSunLongitude`, `Seasons`) | `2026-12-17` | **MIT License** | Nhân tính kinh độ Mặt Trời `15°` cho **24 Tiết khí** (`solar-terms`). |
| `src-hko-solar-terms` | **Hong Kong Observatory (HKO)** — *24 Solar Terms* (`DATA.GOV.HK` XML / Tables) | `https://www.hko.gov.hk/en/gts/time/24solarterms.htm` · `https://data.gov.hk` | `2026-12-17` | **HKSARG Open Data Terms** (miễn phí đối chiếu, không bán lại raw data) | Oracle đối chiếu chéo **24 Tiết khí** (`UTC+8` quy đổi `-1h` về `UTC+7`). |
| `src-vn-laws-tz` | Quyết định `121-CP` (`1967`) & `134/2002/QĐ-TTg` (`2002`) | Văn bản Nhà nước CHXHCN VN | `2026-12-17` | Văn bản quy phạm pháp luật công khai | Căn cứ quy đổi `UTC+7` (`Asia/Ho_Chi_Minh`) cho Tiết khí & Giờ dân dụng. |
| `src-hoang-xuan-han` | **GS. Hoàng Xuân Hãn** — *Lịch và lịch Việt Nam* (`1982`) | Chuyên khảo khoa học | `2026-12-17` | Bản quyền tác giả/NXB *(chỉ tham chiếu quy tắc, không sao chép toàn văn)* | Căn cứ quy ước lịch pháp Việt Nam (Can Chi, Tiết khí, tháng nhuận). |
| `src-le-thanh-lan` | **PGS.TS. Lê Thành Lân** — *Lịch hai mươi mốt thế kỷ (0001–2100)* | Ấn phẩm NXB / Viện Nghiên cứu Hán Nôm | `2026-12-17` | Bản quyền xuất bản *(chỉ tra cứu đối chiếu thủ công các mốc fixture)* | Oracle đối chiếu thủ công Can Chi ngày/tháng/năm, thời điểm Tiết khí `UTC+7` và giờ Hoàng đạo theo lịch VN. |
| `src-truyen-thong-hoang-dao` | Hệ thống quy tắc cổ truyền 12 Thần Sát Hoàng đạo (*Hiệp Kỷ Biện Phương Thư* / *Ngọc Hạp Thông Thư*) | Tài liệu cổ điển phương Đông (công thức khởi Thanh Long theo Địa Chi ngày) | `2026-12-17` | Tri thức văn hóa truyền thống công cộng (quy tắc toán học ánh xạ 12 cung; không sao chép văn bản biên tập riêng của bên thứ ba) | Quy tắc tra cứu 12 Giờ Hoàng đạo / Hắc đạo (đối chiếu chéo thực tế với `src-le-thanh-lan` ở `C09`). |

> **Lưu ý bản quyền trang AstroPixels Solstices/Equinoxes:** Qua kiểm tra ngày `2026-12-17`, các trang tổng hợp bảng điểm phân/điểm chí riêng trên `astropixels.com` ghi bản quyền *All rights reserved* (khác với catalog pha Trăng NASA cho phép tái sử dụng kèm ghi nhận nguồn). Do đó **không** scrape/tái phân phối bảng Solstices/Equinoxes từ AstroPixels; dùng **HKO 24 Solar Terms Open Data (`DATA.GOV.HK`)** kết hợp `astronomy-engine` (`MIT`) và đối chiếu thủ công *Lê Thành Lân*.

### 5.2 Ma trận Sẵn sàng Mở khóa Gate `FR-07` Hiện tại (`S04` → `G02`)

| Thành phần `FR-07` | Điều kiện 1: Quy ước rõ | Điều kiện 2: Nguồn & License | Điều kiện 3: Fixture độc lập (`C07`–`C09`) | Điều kiện 4: Chủ dự án duyệt (`S15`/`G02`) | Trạng thái hiện tại (Trước `G02`) |
|---|---|---|---|---|---|
| **`solarTerm` (24 Tiết khí)** | Đã đặc tả (§3) | Đạt (`MIT` + HKO Open Data + VN) | Chưa chạy (`pending-at-C08`) | Chờ duyệt (`D-S04-03`) | **`unavailable`** (Khả thi mở khóa cao nhất ở MVP) |
| **`canChi` (Năm/Tháng/Ngày)** | Đề xuất Hệ A vs B (§2.4) | Đạt (Công thức JDN/Ngũ Hổ Độn + đối chiếu *Lê Thành Lân*) | Chưa chạy (`pending-at-C07`) | Chờ chốt Hệ A/B & duyệt (`D-S04-01`, `D-S04-03`) | **`unavailable`** |
| **`auspiciousHours` (12 Giờ Hoàng đạo)** | Đề xuất H1 vs H2 (§4.4) | Cần xác nhận chốt quy ước dân gian & đối chiếu `C09` | Chưa chạy (`pending-at-C09`) | Chờ chốt H1/H2 & duyệt bật hay ẩn (`D-S04-02`, `D-S04-03`) | **`unavailable`** |

### 5.3 Thiết kế Trạng thái `unavailable` (Khi chưa đủ điều kiện hoặc Chủ dự án quyết định tạm ẩn)
1. **Engine contract (`packages/calendar-engine`):**
   - Mỗi trường `canChi`, `solarTerm`, `auspiciousHours` trong `DayInfo` đánh giá độc lập qua `culturalConfig`.
   - Khi bị tắt hoặc thiếu `sourceIds` hợp lệ:
     ```ts
     {
       status: "unavailable",
       reason: "Quy tắc hoặc nguồn dữ liệu mục này chưa được phê duyệt công bố trong phiên bản hiện tại."
     }
     ```
   - Tuyệt đối **không** trả `{ status: "verified", value: ... }` với chuỗi rỗng `""`, `"Đang cập nhật"` hay dữ liệu giả.
2. **UI/API contract (`SCR-01`, `SCR-02`, `/api/v1`):**
   - Nếu **tất cả** `FR-07` bị ẩn hoặc **từng phần** trả `unavailable`:
     - Dữ liệu lõi `solar`, `lunar`, `weekday`, `holidays` vẫn hiển thị bình thường (`AC-07`, `TC-012`).
     - Riêng phần `unavailable` được **ẩn sạch block chi tiết** (hoặc hiển thị thông báo trung tính ngắn gọn ở mục chuyên biệt trên `SCR-02` tùy thiết kế `U04`/`U05`), không làm vỡ lưới/bố cục trang.
   - Khi bất kỳ phần nào ở trạng thái `verified`: bắt buộc hiển thị **nhãn tham khảo văn hóa** (với `auspiciousHours` / phần dân gian) và **liên kết nguồn + `rulesVersion`** tới `/gioi-thieu`.

---

## 6. Kế hoạch Kiểm thử & Bộ Fixture Độc lập `FR-07` (`C07`, `C08`, `C09`, `Q01`)

> **Cam kết không bịa dữ liệu:** Mọi giá trị `expected` cụ thể của các mốc thực tế dưới đây đang ở trạng thái `pending-verification-at-C07..C09` và bắt buộc phải được trích xuất/đối chiếu trực tiếp từ nguồn độc lập (`HKO 24 Solar Terms`, `Lê Thành Lân`, `Hoàng Xuân Hãn`) khi thực hiện `C07`–`C09`.

### 6.1 Nhóm Test `C07` — `can-chi`
1. **Can Chi Ngày (JDN invariant & `2000-01-01` anchor):**
   - Kiểm chứng tính chất cộng `1` ngày dương → tăng cả Can và Chi thêm `1` (`mod 10`, `mod 12`) qua toàn bộ dải năm hỗ trợ; cộng `60` ngày → lặp lại đúng Can Chi cũ.
   - Kiểm chứng giao năm dương (`31/12` → `01/01`), năm nhuận (`28/02/2024` → `29/02/2024` → `01/03/2024`), mốc `2000-01-01` (`JDN 2451545` — đối chiếu `src-le-thanh-lan` tại `C07`).
2. **Can Chi Năm & Tháng (không trộn quy ước):**
   - **Nếu chốt Hệ A (`vn-canchi-tet-lunar-v1`):**
     - Kiểm tra giao thừa (29/30 tháng Chạp) sang Mùng 1 Tết: Can Chi năm & tháng chuyển đúng ngày Mùng 1 Tết (`pending-verification-at-C07`, gồm các năm lệch VN–TQ `1985`, `2007`).
     - Kiểm tra năm nhuận (bao gồm chu kỳ `2033–2034` nhuận tháng 11): tháng nhuận mang đúng Can Chi tháng chính liền trước theo thiết kế.
   - **Nếu chốt Hệ B (`vn-canchi-tietkhi-v1`):**
     - Kiểm tra biên trước/sau thời điểm Lập Xuân và 12 Tiết đầu tháng (`pending-verification-at-C07`).
3. **Unavailable Gate test:** Khi `canChiEnabled === false` hoặc thiếu `sourceIds` → `dayInfo.canChi.status === "unavailable"`.

### 6.2 Nhóm Test `C08` — `solar-terms`
1. **Độ chính xác 24 Tiết khí so với Oracle độc lập:**
   - Đối chiếu toàn bộ 24 tiết khí các năm mẫu (gồm năm nhuận dương `2024`, năm thường `2026`, năm thế kỷ/biên `1901`, `2000`, `2100`, năm lệch `1985`, `2007`, `2033`) với bảng **HKO 24 Solar Terms (`UTC+8` minus 1h)** và *Lê Thành Lân* (`pending-verification-at-C08`). Sai số thời điểm không làm lệch ngày dân dụng `UTC+7`.
2. **Ca biên chuyển tiết sát nửa đêm (`23:55–00:05 UTC+7` & `23:00–23:59 UTC+7`):**
   - Quét toàn bộ dải năm hỗ trợ để trích ra danh sách ngày có chuyển tiết quanh `00:00 UTC+7`; xác minh `isTransitionDay === true` nằm đúng ngày dân dụng `UTC+7`, không lệch sang ngày `UTC+8`.
3. **Chuỗi liên tục ngày thường & ngày giao tiết:**
   - Ngày `D - 1`: `isTransitionDay === false`, `name === <Tiết trước>`.
   - Ngày `D` (giao tiết): `isTransitionDay === true`, `name === <Tiết mới>`, `transitionAt` có offset `+07:00`.
   - Ngày `D + 1`: `isTransitionDay === false`, `name === <Tiết mới>`.
4. **Unavailable Gate test:** Khi `solarTermEnabled === false` hoặc thiếu `sourceIds` → `dayInfo.solarTerm.status === "unavailable"`.

### 6.3 Nhóm Test `C09` — `culture` (`auspiciousHours`)
1. **Property Invariants cho `HourRange[]` (chạy trên toàn bộ 12 Địa Chi ngày & cả 2 phương án H1/H2):**
   - Đúng `13` segment mỗi ngày; `startMinute === 0` ở phần tử đầu, `endMinuteExclusive === 1440` ở phần tử cuối; liền mạch không khe hở, không overlap.
   - Có đủ cả 2 segment `Tý` (`0..60` và `1380..1440`) cùng `hourGroupKey: "ty"`.
   - Trong phương án H1: luôn có đúng `6` canh giờ (`Tý` tính 1 canh gồm 2 segment, tổng `7` segment) mang `type: "good"` và `6` canh giờ mang `type: "other"`.
2. **Golden Fixtures theo 6 cặp Địa Chi ngày:**
   - Kiểm chứng tối thiểu 6 ngày đại diện cho 6 cặp (`Dần/Thân`, `Mão/Dậu`, `Thìn/Tuất`, `Tỵ/Hợi`, `Tý/Ngọ`, `Sửu/Mùi`) đối chiếu với *Lê Thành Lân* / bảng tra Việt Nam (`pending-verification-at-C09`).
   - Nếu chọn H2: test thêm ngày cuối tháng/cuối năm chuyển sang `dayChi(D + 1)` ở khung `23:00–24:00`.
3. **Unavailable Gate & Disclaimer (`TC-012`):**
   - Khi `auspiciousHoursEnabled === false` hoặc thiếu `sourceIds` → `dayInfo.auspiciousHours.status === "unavailable"`, dữ liệu `solar`/`lunar` giữ nguyên `ok: true`.

---

## 7. Danh sách Quyết định Cần Chủ Dự án Duyệt (`S04` → `S15` / `G02`)

| Mã quyết định | Nội dung cần Chủ dự án duyệt | Phương án đề xuất (`Proposed`) | Phương án thay thế | Mốc chốt |
|---|---|---|---|---|
| **`D-S04-01`** (`ADR-008`) | **Quy ước chuyển Can Chi Năm & Tháng** | **Hệ A (`vn-canchi-tet-lunar-v1`):** Năm đổi theo Mùng 1 Tết (`lunar.year`), tháng đổi theo `lunar.month` (Ngũ Hổ Độn), tháng nhuận giữ Can Chi tháng chính liền trước. | **Hệ B (`vn-canchi-tietkhi-v1`):** Năm đổi theo tiết Lập Xuân (`315°`), tháng đổi theo 12 Tiết khí đầu tháng. | `S15`, `G02` |
| **`D-S04-02`** (`ADR-008`) | **Quy ước Giờ Tý `23:00–24:00` (`Dạ Tý`) trong 12 Giờ Hoàng đạo** | **Phương án H1 (`Civil-day Lookup`):** Chia 2 segment `[0, 60)` và `[1380, 1440)` cùng dùng bảng Địa Chi ngày `D`, kèm chú thích liên thông qua nửa đêm. | **Phương án H2 (`Next-day Dạ Tý`):** `[1380, 1440)` tra theo Địa Chi ngày `D + 1`. | `S15`, `G02` |
| **`D-S04-03`** (`ADR-008`, `ADR-016`) | **Phạm vi `FR-07` bật ở bản phát hành MVP đầu tiên** | Đề xuất bật lần lượt từng phần sau khi pass fixture `C07`–`C09`: ưu tiên **`solarTerm` + `canChi`**, và xét bật **`auspiciousHours`** kèm disclaimer bắt buộc; bất kỳ phần nào chưa kịp verify giữ **`unavailable`**. | Chỉ bật `solarTerm` + `canChi` (tạm ẩn `auspiciousHours` ở MVP); hoặc tạm ẩn toàn bộ `FR-07` (`unavailable`) để ra mắt lõi `DATA-CORE` trước theo Phương án A (`ADR-016`). | `S15`, `G02` |
| **`D-S04-04`** (`ADR-008`) | **Xác nhận phạm vi `Out-of-Scope MVP` cho `FR-07`** | Giữ nguyên quyết định `A01`: **không** đưa *việc nên làm / kiêng kỵ*, *xem ngày tốt theo mục đích* (`FR-08`) vào `FR-07` MVP (thuộc `P1` / `X01`). | — *(Đã chốt ở `A01`, nhắc lại để bảo vệ scope tại `S04`)* | Đã chốt `A01` |
