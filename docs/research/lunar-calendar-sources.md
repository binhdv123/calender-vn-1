# Khảo sát Nguồn Lịch Âm Việt Nam, License và Phương án Đối chiếu Độc lập

- **Task ID:** `S01`
- **Trạng thái:** `IN_REVIEW` *(Chờ Reviewer Agent độc lập kiểm tra; quyết định chọn phương án cuối cùng chốt tại `S02` và `G02`)*
- **Ngày kiểm tra nguồn:** `2026-12-17`
- **Phụ thuộc đã hoàn tất:** `A03` (`DONE`), `A04` (`DONE`)
- **Tài liệu tham chiếu:**
  - [MASTER_DESIGN.md](../MASTER_DESIGN.md) (v1.2, §5.1–§5.2, §5.6, §15.1)
  - [00-product-brief.md](../00-product-brief.md) (`A01` — phạm vi mục tiêu `1900–2100`, chỉ công bố phạm vi đã kiểm chứng)
  - [traceability.md](../requirements/traceability.md) (`A03` — `DATA-CORE`, `AC-05`)
  - [ADR-001-002-016.md](../adr/ADR-001-002-016.md) & [decision-log.md](../project/decision-log.md) (`A04` — `BLK-02` / `ADR-006`, `ADR-007`)
  - [.agents/rules/02-coding-and-calendar-data.md](../../.agents/rules/02-coding-and-calendar-data.md)

---

## 1. Mục tiêu & Nguyên tắc Khảo sát

Theo `MASTER_DESIGN.md` (§5.2, §5.6) và tiêu chí nghiệm thu của `S01`:
1. So sánh toàn diện **4 hướng tiếp cận**: Thuật toán thiên văn thuần, Thư viện mã nguồn mở có sẵn, Bảng tra tĩnh (Lookup table), và Mô hình lai (**Hybrid**).
2. Xác minh **nguồn gốc, link/tài liệu gốc, ngày kiểm tra, quyền sử dụng (license)** — đặc biệt kiểm tra rủi ro thương mại và rủi ro kế thừa mã nguồn có điều khoản phi thương mại.
3. Đối chiếu **quy ước lịch pháp Việt Nam** (`UTC+7` / `Asia/Ho_Chi_Minh`, xử lý tháng nhuận bằng `isLeapMonth: boolean`, cấm dùng `month = 13`, và bối cảnh múi giờ lịch sử trước 1975).
4. **Không chọn thư viện chỉ vì tên gọi hay vì pass kiểm thử round-trip** (`solarToLunar(lunarToSolar(d)) == d`), vì:
   - Nhiều thư viện phổ biến mang nhãn âm lịch thực chất dùng múi giờ `UTC+8` (Trung Quốc).
   - Round-trip chỉ chứng minh tính nghịch đảo nội tại của chính thuật toán đó, **không chứng minh tính đúng đắn so với lịch thực tế**.
5. Đề xuất **phương án đối chiếu độc lập (Independent Verification / Oracle Plan)** làm đầu vào trực tiếp cho `S02`, `S03`, `C03`–`C05` và `Q01`.

---

## 2. Cơ sở Quy ước Lịch Âm Việt Nam Hiện đại & Lịch sử

| Hạng mục | Quy ước & Căn cứ | Ý nghĩa đối với Calendar Engine (`S02`–`C05`) |
|---|---|---|
| **Múi giờ chuẩn hiện hành** | **Múi giờ thứ 7 (`UTC+7`)**, lấy kinh tuyến `105° Đông` làm chuẩn, không áp dụng giờ mùa hè (DST).<br>- Căn cứ: **Quyết định số 121-CP** ngày `08/08/1967` của Hội đồng Chính phủ (hiệu lực từ `01/01/1968`) và **Quyết định số 134/2002/QĐ-TTg** ngày `14/10/2002` của Thủ tướng Chính phủ. | Mọi thời điểm **Sóc** (New Moon — xác định ngày mùng 1 âm lịch) và **Trung khí / Tiết khí** (kinh độ Mặt Trời bội số của `30°` / `15°`) phải quy đổi sang ngày dân dụng theo **`UTC+7` (`Asia/Ho_Chi_Minh`)**, không dùng `UTC+8`. |
| **Nguyên tắc lịch âm dương** | - Tháng 11 âm lịch luôn chứa điểm **Đông chí** (kinh độ Mặt Trời `270°`).<br>- Ngày Sóc rơi vào ngày dân dụng nào (`00:00:00`–`23:59:59 UTC+7`) thì ngày đó là mùng 1.<br>- Trong năm nhuận (13 tháng âm giữa hai Đông chí), **tháng nhuận** là tháng đầu tiên không chứa Trung khí (tính từ sau Đông chí) và mang cùng số tháng với tháng liền trước. | Phải biểu diễn tháng nhuận bằng **`isLeapMonth: boolean`** (cấm dùng `month = 13`). Cần xử lý đúng các năm có phân bố trung khí đặc biệt như năm **2033** (nhuận tháng 11 âm lịch: `22/12/2033`–`19/01/2034` dương lịch). |
| **Khác biệt với Lịch Trung Quốc (`UTC+8`)** | Trung Quốc tính theo `UTC+8` (`120° Đông`), sớm hơn Việt Nam 1 giờ. Khi điểm Sóc xảy ra trong khoảng **`23:00–23:59 UTC+7`** (tức `00:00–00:59 UTC+8`), Việt Nam bước sang mùng 1 ở ngày trước Trung Quốc 1 ngày; khi kéo theo dịch chuyển Trung khí, tháng nhuận có thể khác nhau. | - **Tết 1985 (Ất Sửu):** Việt Nam `21/01/1985` vs Trung Quốc `20/02/1985` (lệch 1 tháng).<br>- **Tết 2007 (Đinh Hợi):** Việt Nam `17/02/2007` vs Trung Quốc `18/02/2007` (lệch 1 ngày).<br>→ **Cấm** dùng thư viện lịch Trung Quốc (`UTC+8`) thay trực tiếp cho lịch Việt Nam. |
| **Biến động múi giờ lịch sử (`1900–1975`)** | Trước thống nhất: từ `01/01/1960` đến tháng `04/1975`, chính quyền miền Nam (VNCH) áp dụng `UTC+8` ("Giờ chuẩn Sài Gòn"), còn miền Bắc áp dụng `UTC+7` (và chuẩn hóa `121-CP` từ `1968`). Ngày `13/06/1975` cả nước thống nhất về `UTC+7`. | **Rủi ro lớn cho mục tiêu `1900–2100`:** `S02` (`ADR-005`, `ADR-006`) phải chốt rõ trước Chủ dự án: tính toàn dải `1900–2100` đồng nhất theo quy ước hiện đại `UTC+7`, hay phân vùng lịch sử theo miền/thời kỳ (hoặc giới hạn dải công bố đã đối chiếu). |
| **Sai số thiên văn dài hạn ($\Delta T$)** | Sai lệch giữa Thời gian Quốc tế (`UT`) và Thời gian Động lực/Mặt Đất (`TT`/`TDT`) do tốc độ tự quay Trái Đất thay đổi. | Nếu không áp dụng xấp xỉ $\Delta T$ phù hợp, thời điểm Sóc ở các thập kỷ đầu `1900` hoặc cuối `2100` có thể lệch vài phút, gây sai ngày âm nếu Sóc rơi sát `00:00 UTC+7`. |

---

## 3. Khảo sát Chi tiết Nguồn, Thư viện & Tài liệu Gốc *(Kiểm tra ngày `2026-12-17`)*

### 3.1 Nhóm A — Thuật toán Thiên văn & Tài liệu Học thuật Nền tảng

| Tên nguồn / Công trình | Link / Tài liệu gốc | Ngày kiểm tra | Quyền sử dụng / License | Phạm vi & Đặc điểm kỹ thuật | Đánh giá sử dụng cho Lịch Việt |
|---|---|---|---|---|---|
| **Thuật toán Âm lịch Việt Nam — TS. Hồ Ngọc Đức** (`amlich-hnd.js` / Java) | Trang gốc lịch sử: `https://www.informatik.uni-leipzig.de/~duc/amlich/` *(nhiều bản mirror cộng đồng)* | `2026-12-17` | **Copyright © 2004 / 2006 Ho Ngoc Duc — Phi thương mại (Non-commercial).** Cho phép sử dụng, sao chép, chỉnh sửa cho mục đích **cá nhân, học tập, cộng đồng, phi thương mại** nếu giữ thông báo bản quyền; **không** phải giấy phép MIT/Apache/BSD. Dùng thương mại cần xin phép tác giả. | Chuyển thể công thức thiên văn Jean Meeus sang `UTC+7`, có tham số `timeZone`, đã vá edge case năm `2033` (bản 03/2004). Web gốc mặc định `1800–2199`. | **Giá trị tham khảo thuật toán rất cao**, nhưng **không được copy-paste mã nguồn gốc `amlich-hnd.js`** vào sản phẩm có khả năng vận hành/thương mại nếu chưa có văn bản cho phép từ tác giả. |
| **Jean Meeus — *Astronomical Algorithms*** | Sách chuyên khảo: *Astronomical Algorithms* (Willmann-Bell, Ed. 1/2) | `2026-12-17` | Công thức toán học/thiên văn là tri thức khoa học công khai; sách giữ bản quyền in ấn (không sao chép văn bản/mã kèm sách nguyên xi). | Bộ công thức chuẩn quốc tế để tính Julian Day, pha Trăng (New Moon), kinh độ Mặt Trời (VSOP87 rút gọn) và $\Delta T$. | **Phù hợp** để tự cài đặt sạch (*clean-room*) bằng Pure TypeScript trong `packages/calendar-engine`, nhưng cần đội ngũ kiểm chứng bằng fixture độc lập và kiểm tra biên $\Delta T$. |
| **`astronomy-engine` (Don Cross / `cosinekitty`)** | Repo: `https://github.com/cosinekitty/astronomy`<br>NPM: `https://www.npmjs.com/package/astronomy-engine` (v`2.1.19`) | `2026-12-17` | **MIT License** (cho phép thương mại & phi thương mại, miễn giữ thông báo bản quyền). | Tính toán cơ học thiên thể chính xác cao (VSOP87 / mô hình Mặt Trăng), không phụ thuộc runtime ngoài, có TypeScript definitions (`EclipticLongitude`, `SearchMoonQuarter`, `Illumination`). **Chưa có logic lịch âm dương**. | **Ứng viên mạnh cho tầng thiên văn** (hoặc dùng làm công cụ đối chiếu thiên văn phụ trợ) nhờ license MIT rõ ràng, độ chính xác cao; vẫn cần viết riêng tầng quy tắc lịch Việt Nam (`UTC+7`, Đông chí, tháng nhuận) và đối chiếu độc lập. |
| **Reingold & Dershowitz — *Calendrical Calculations*** | Sách chuyên khảo (Cambridge University Press) | `2026-12-17` | **Bản quyền Cambridge University Press** đối với văn bản và mã nguồn Lisp/Java đi kèm sách; không được sao chép mã nguồn sách khi chưa có phép. | Đặc tả chặt chẽ toán học chuyển đổi lịch Đông Á (`chinese-from-fixed` / điều chỉnh kinh tuyến địa phương). | Chỉ dùng **tham khảo phương pháp học thuật**, không sao chép trực tiếp mã nguồn từ sách. |

---

### 3.2 Nhóm B — Thư viện NPM / JavaScript / TypeScript Hiện có

| Package / Repo | Link gốc | Ngày kiểm tra | License công bố | Tech & Múi giờ | Giới hạn & Rủi ro phát hiện khi khảo sát | Kết luận sơ bộ |
|---|---|---|---|---|---|---|
| **`@dqcai/vn-lunar`** | Repo: `https://github.com/cuongdqpayment/dqcai-vn-lunar`<br>NPM: `https://www.npmjs.com/package/@dqcai/vn-lunar` (v`1.0.1`–`1.7.2`) | `2026-12-17` | **MIT License** (theo metadata repo/npm của tác giả wrapper) | TypeScript, zero dependency, hỗ trợ phạm vi `1200–2199`, `UTC+7`, có Can Chi. | **Rủi ro provenance & license kế thừa:** Cần audit trực tiếp mã nguồn xem tác giả cài đặt độc lập từ Meeus hay port lại từ `amlich-hnd.js` (vốn mang điều khoản phi thương mại). Chưa có bộ fixture độc lập chuẩn hóa kèm repo cho toàn dải `1900–2100`. | Không dùng mù quáng; nếu xét dùng hoặc tham khảo, bắt buộc kiểm tra source + đối chiếu độc lập. |
| **`@nghiavuive/lunar_date_vi`** | Repo: `https://github.com/NghiaCaNgao/LunarDate`<br>NPM: `https://www.npmjs.com/package/@nghiavuive/lunar_date_vi` (v`2.0.1`) | `2026-12-17` | **ISC License** | JS/TS, remake dựa trên thuật toán Hồ Ngọc Đức, tính âm dương, Can Chi, tiết khí, giờ hoàng đạo. | Tác giả nêu rõ làm lại từ thuật toán Hồ Ngọc Đức → **rủi ro kế thừa license gốc** tương tự; trộn lẫn `DATA-CORE` với `DATA-CULT` (giờ hoàng đạo, Can Chi) chưa tách quy ước trường phái theo `ADR-016`. | Không phù hợp dùng trọn gói cho kiến trúc tách `DATA-CORE`/`DATA-CULT` và `FR-07` Gate của Lịch Việt. |
| **`date-chinese`** (`commenthol`) | Repo: `https://github.com/commenthol/date-chinese`<br>NPM: `https://www.npmjs.com/package/date-chinese` | `2026-12-17` | **MIT License** | JS (CJS/ESM), hỗ trợ lịch Trung Quốc, Hàn Quốc và **biến thể Việt Nam (`UTC+7`)**, 24 tiết khí, cache tính toán. | Cần kiểm tra hỗ trợ TypeScript strict definitions, cơ chế tính thiên văn nội bộ (có xử lý đủ `1900–2100` và biên Sóc sát nửa đêm như năm `1985`, `2007`, `2033` hay không), và tách phần lịch sử trước 1975. | **Đáng đối chiếu chéo**; nếu chọn làm dependency cần verify TypeScript strict + fixture độc lập. |
| **`lunar-typescript`** (`6tail`) | Repo: `https://github.com/6tail/lunar-typescript`<br>NPM: `https://www.npmjs.com/package/lunar-typescript` | `2026-12-17` | **MIT License** (© 2020 6tail) | TypeScript, zero dependency, nhiều tính năng almanac. | **SAI QUY ƯỚC VIỆT NAM:** Tuân theo **lịch Trung Quốc (`UTC+8`)**, dẫn đến sai ngày Tết/tháng nhuận Việt Nam ở các năm lệch múi giờ (`1985`, `2007`, v.v.). | **LOẠI** — vi phạm quy tắc không dùng lịch Trung Quốc thay cho lịch Việt Nam. |
| **`vanng822/amlich`** | Repo: `https://github.com/vanng822/amlich` | `2026-12-17` | **Không có file `LICENSE`** trong repo gốc *(mặc định All Rights Reserved)* | Node.js port từ Hồ Ngọc Đức. | Thiếu file license rõ ràng, kế thừa code Hồ Ngọc Đức, không phải TypeScript strict hiện đại. | **LOẠI** — rủi ro pháp lý bản quyền rõ ràng. |
| **`@forvn/vn-lunar-calendar`** | NPM: `https://www.npmjs.com/package/@forvn/vn-lunar-calendar` | `2026-12-17` | Khai báo MIT trên metadata nhưng **thiếu liên kết repo nguồn công khai minh bạch** | TypeScript, phạm vi `1200–2199`, JDN math. | Thiếu provenance mã nguồn mở kiểm chứng được, không rõ mức bảo trì và nguồn đối chiếu. | **LOẠI** — không đạt chuẩn audit provenance. |

---

### 3.3 Nhóm C — Bảng tra Tĩnh & Tài liệu Đối chiếu Độc lập

| Nguồn / Bảng tra | Link / Tài liệu gốc | Ngày kiểm tra | License / Quyền sử dụng | Múi giờ & Phạm vi | Vai trò phù hợp |
|---|---|---|---|---|---|
| **NASA / Fred Espenak — *Six Millennium Catalog of Phases of the Moon*** | `https://astropixels.com/ephemeris/phasescat/phasescat.html` *(liên kết từ hệ thống NASA Eclipse / Fred Espenak)* | `2026-12-17` | **Cho phép tái sử dụng miễn phí** (*"Permission is freely granted to reproduce this data when accompanied by an acknowledgment"* tới Fred Espenak & NASA). | Thời điểm Sóc (`New Moon`) theo **`UT`** với độ chính xác từng phút, bao phủ `1901–2100` (và rộng hơn). | **Nguồn thiên văn độc lập bậc 1** để kiểm chứng mọi thời điểm Sóc `UT + 7h` (đặc biệt các điểm Sóc sát `00:00 UTC+7` trong `1900–2100`). |
| **Hong Kong Observatory (HKO) — *Gregorian-Lunar Calendar Conversion Table (1901–2100)*** | Portal: `https://www.hko.gov.hk/en/gmt/gmt.htm` *(Open Data qua DATA.GOV.HK)* | `2026-12-17` | **HKSARG Open Data Terms of Use:** Miễn phí tái sử dụng cho cả thương mại và phi thương mại (cấm bán lại trực tiếp raw data). | **`UTC+8` (Hong Kong / Bắc Kinh)**, dải `1901–2100`. | **Không dùng trực tiếp làm lịch Việt Nam** vì lệch `+1h`. Dùng để **đối chiếu chéo (cross-check)** và tự động phát hiện toàn bộ các tháng trong `1901–2100` có khả năng lệch giữa `UTC+7` và `UTC+8` khi kết hợp bảng Sóc `UT` của NASA. |
| **GS. Hoàng Xuân Hãn — *Lịch và lịch Việt Nam*** | Chuyên khảo khoa học (1982; Giải thưởng Hồ Chí Minh năm 2000) | `2026-12-17` | Tài liệu học thuật có bản quyền tác giả/NXB (trích dẫn tham khảo quy tắc lịch pháp, không scan/redistribute nguyên cuốn). | Lịch pháp cổ truyền & hiện đại Việt Nam. | **Tài liệu chuẩn gốc về quy ước lịch pháp Việt Nam** (cách đặt tháng nhuận, ngày Sóc, Đông chí, Can Chi theo lịch sử Việt Nam). |
| **PGS.TS. Lê Thành Lân — *Lịch hai mươi mốt thế kỷ (0001–2100)*** | Ấn phẩm NXB / Viện Nghiên cứu Hán Nôm | `2026-12-17` | Ấn phẩm xuất bản có bản quyền (dùng để **tra cứu đối chiếu thủ công các mốc fixture**, không sao chép nguyên bảng dữ liệu thương mại). | Niên biểu lịch sử & đối chiếu `1544–2100` tại Việt Nam. | **Oracle đối chiếu lịch sử Việt Nam** (kiểm chứng các năm đặc biệt như `1967–1968`, `1975`, `1985`, `2007`, các mốc Tết và tháng nhuận). |
| **Lịch công bố hằng năm & Văn bản Nhà nước VN** | Quyết định `121-CP` (1967), `134/2002/QĐ-TTg` (2002) trên Cổng TTĐT Chính phủ (`chinhphu.vn`) & Thư viện Pháp luật | `2026-12-17` | Văn bản quy phạm pháp luật công khai của Nhà nước CHXHCN Việt Nam. | `UTC+7` (hiệu lực từ `01/01/1968` miền Bắc; `13/06/1975` toàn quốc). | Căn cứ pháp lý chuẩn hóa múi giờ `UTC+7` cho `DATA-CORE` và phân tách `FR-06` (`public-holiday`). |

---

## 4. Ma trận So sánh Trade-off 4 Phương án Kiến trúc (`S01`)

| Tiêu chí đánh giá | 1. Thuật toán Thuần (Clean-room TS theo Meeus hoặc `astronomy-engine` MIT) | 2. Dùng trực tiếp Thư viện Âm lịch NPM (`@dqcai/vn-lunar`, `date-chinese`, v.v.) | 3. Bảng tra Tĩnh thuần túy (`Lookup Table` 1900–2100) | 4. **Hybrid (Đề xuất): Clean-room TS Engine + Bảng đối chiếu / Golden Fixtures độc lập** |
|---|---|---|---|---|
| **An toàn License & Pháp lý** | **Cao** nếu tự viết clean-room từ công thức thiên văn công khai hoặc dùng `astronomy-engine` (`MIT`). | **Trung bình – Thấp**: nhiều package VN không rõ có sao chép code phi thương mại của Hồ Ngọc Đức hay không; `vanng822/amlich` thiếu LICENSE. | **Thấp – Trung bình**: không có bộ bảng tra lịch âm Việt Nam `1900–2100` đầy đủ dưới giấy phép Open Data công khai miễn phí tái phân phối. | **Cao nhất**: Mã nguồn tính toán sạch (`MIT` / tự viết thuộc bản quyền dự án) + fixture kiểm chứng lấy từ nguồn hợp pháp (NASA `UT` + đối chiếu công trình học thuật). |
| **Đúng quy ước Việt Nam (`UTC+7`, `isLeapMonth`)** | **Cao** nếu tự kiểm soát 100% logic Sóc/Trung khí/Đông chí theo `UTC+7`. | **Rủi ro**: `lunar-typescript` sai vì `UTC+8`; các lib VN cần kiểm từng dòng code ở điểm biên. | **Cao** nếu bảng tra đã kiểm chứng, nhưng khó chứng minh cho các năm tương lai xa chưa in lịch chính thức. | **Cao nhất**: Engine thuần `UTC+7` + bảng kiểm chứng đối chiếu từng trường hợp biên (`1985`, `2007`, `2033`). |
| **Độ chính xác thiên văn & $\Delta T$** | Phụ thuộc công thức chọn: Meeus rút gọn dễ sai vài phút ở biên `1900`/`2100` nếu thiếu $\Delta T$; `astronomy-engine` (VSOP87) rất chính xác. | Khó kiểm soát nếu thư viện dùng công thức rút gọn cũ hoặc hardcode sai số. | Chính xác theo nguồn lập bảng, nhưng không linh hoạt xử lý quy ước lịch sử nếu đổi giả định ở `S02`. | **Kiểm soát chủ động**: có thể dùng mô hình chính xác cao (`VSOP87`/Meeus kèm $\Delta T$) và gắn cảnh báo cho mọi ngày có Sóc sát nửa đêm (±5 phút quanh `00:00 UTC+7`). |
| **Tách biệt khỏi Framework & Zero-N+1 (`MASTER_DESIGN.md` §4.5)** | **Rất tốt** (Pure TypeScript trong `packages/calendar-engine`). | Phụ thuộc API/runtime của thư viện ngoài; một số lib trộn luôn `CanChi`/`HoangDao` không khớp `CulturalInfo<T>`. | Tốn dung lượng bundle/DB nếu lưu cả 73.400+ ngày (trái nguyên tắc `MASTER_DESIGN.md` §4.1: không lưu mọi ngày vô cớ). | **Tuyệt đối tuân thủ**: Engine tính thuần deterministically, dữ liệu kiểm chứng/bảng tóm tắt chỉ dùng ở test/audit hoặc bảng ngoại lệ nhỏ nếu cần. |
| **Khả năng Audit & Sửa lỗi (`ADR-016` §3)** | Dễ sửa công thức & tăng `rulesVersion`, nhưng phải tự viết test từ đầu. | Khó vá nhanh nếu bug nằm trong thư viện bên thứ ba. | Dễ audit một dải cố định, khó mở rộng ngoài bảng. | **Tối ưu**: Mọi lỗi phát hiện đều thêm ngay vào regression fixture, cập nhật `rulesVersion` và chạy lại toàn bộ dải `1900–2100`. |
| **Chi phí triển khai & bảo trì** | Cao hơn ở bước cài đặt & verify ban đầu. | Thấp nhất ban đầu, nhưng rủi ro nợ kỹ thuật/pháp lý cao. | Cao về thu thập & xin phép dữ liệu bảng. | Trung bình — cao hơn dùng lib sẵn ở bước đầu nhưng **an toàn nhất** cho sản phẩm dài hạn. |

---

## 5. Phương án Đối chiếu Độc lập (Independent Verification Plan)

Để **không bao giờ rơi vào bẫy "dùng chính thuật toán đang test làm oracle"** hoặc **"chỉ test round-trip"**, quy trình kiểm chứng cho `C03`–`C05` và `Q01` phải áp dụng **chiến lược đối chiếu đa nguồn độc lập 3 lớp**:

### Lớp 1 — Đối chiếu Thiên văn Độc lập (Độ chính xác Sóc & Trung khí theo `UTC+7`)
1. Lấy thời điểm Sóc (`New Moon` theo `UT`) trong dải `1900–2100` từ **NASA / Fred Espenak (*Six Millennium Catalog of Phases of the Moon*)** (miễn phí tái sử dụng kèm ghi nhận nguồn).
2. Cộng `+7 giờ` (theo `Quyết định 134/2002/QĐ-TTg`) để xác định ngày dân dụng `UTC+7` của từng ngày mùng 1 âm lịch trong suốt `201` năm (`~2.485` chu kỳ tuần trăng).
3. Đánh dấu toàn bộ các ngày Sóc nằm trong vùng nhạy cảm **`23:55–00:05 UTC+7`** (nơi sai số $\Delta T$ hoặc làm tròn thuật toán có thể đảo ngày) và **`23:00–23:59 UTC+7`** (nơi lịch Việt Nam `UTC+7` khác lịch Trung Quốc `UTC+8`) để kiểm tra thủ công và lập **danh sách ca biên bắt buộc**.

### Lớp 2 — Đối chiếu Chéo Lịch sử & Chuyển đổi Quy ước (`HKO 1901–2100` + Tài liệu Việt Nam)
1. Tải bảng công khai **HKO (`1901–2100`)** (`UTC+8`, hợp lệ theo điều khoản Open Data DATA.GOV.HK).
2. Viết script kiểm định đối chiếu trong giai đoạn phát triển (`C03`/`Q01`):
   - Mọi ngày không có Sóc/Trung khí rơi vào cửa sổ `23:00–00:00 UTC+7` phải trùng khớp hoàn toàn giữa Engine Việt Nam (`UTC+7`) và HKO (`UTC+8`).
   - Mọi năm/tháng **có khác biệt** giữa `UTC+7` và `UTC+8` (như **1985**, **2007**, và bất kỳ năm nào trong `1901–2100` bị dịch Sóc/Trung khí qua mốc nửa đêm) phải được giải thích tường minh bằng dữ liệu Sóc `UT` lớp 1 và đối chiếu với:
     - *Lịch hai mươi mốt thế kỷ (0001–2100)* — Lê Thành Lân.
     - *Lịch và lịch Việt Nam* — Hoàng Xuân Hãn.
     - Lịch Vạn Niên / lịch công bố chính thức đã xác minh tại Việt Nam.

### Lớp 3 — Bộ Golden Fixtures Độc lập & Property Tests (`C03`–`C05`)
Bộ fixture trong `C03` phải có `sourceIds`, `expected`, `provenance` và bao phủ tối thiểu các nhóm sau:
1. **Mốc Tết Nguyên Đán & Giao thừa (`1900–2100`):** Đặc biệt các năm lệch Việt – Trung (**`1985`**, **`2007`**, v.v.) và các năm đầu/cuối biên (**`1900`**, **`1901`**, **`2099`**, **`2100`**).
2. **Mốc Lịch sử Múi giờ Việt Nam:** Các năm quanh **`1967–1968`** (ban hành `121-CP`) và **`1975`** (thống nhất `UTC+7`) — kiểm thử theo đúng phạm vi/quy ước được phê duyệt tại `S02`.
3. **Tháng nhuận & Ca khó:**
   - Năm nhuận tháng 2, tháng 4, tháng 6, tháng 7, tháng 11 (đặc biệt năm **`2033`–`2034`** với tháng 11 nhuận `22/12/2033`–`19/01/2034`).
   - Kiểm tra `isLeapMonth: false` vs `isLeapMonth: true` ra hai ngày dương hoàn toàn khác nhau.
   - Kiểm tra tháng thiếu (29 ngày) vs tháng đủ (30 ngày): nhập ngày `30` ở tháng 29 ngày phải báo `INVALID_LUNAR_DAY`.
4. **Tính chất bất biến (Property Tests — bổ trợ, không thay thế Lớp 1–2):**
   - Đơn điệu (monotonicity): Cộng 1 ngày dương (`addSolarDays`) luôn tăng 1 ngày âm hợp lệ (cuối tháng 29/30 sang mùng 1 tháng kế hoặc tháng nhuận kế).
   - Round-trip toàn bộ ~73.414 ngày trong `1900–2100` (`solarToLunar` ↔ `lunarToSolar`).

---

## 6. Đề xuất Kiến trúc Lịch cho `S02` & `S03` *(Trạng thái: `Proposed` — Chờ phê duyệt tại `S02` / `G02`)*

1. **Phương án đề xuất (`Proposed` cho `ADR-007`):** Áp dụng **Phương án 4 — Hybrid (Clean-room Pure TypeScript Engine + Independent Golden Verification)**:
   - **Lựa chọn tính toán:** Tự triển khai `packages/calendar-engine` bằng **Pure TypeScript** (dựa trên công thức thiên văn Jean Meeus + $\Delta T$ hoặc sử dụng nhân tính thiên văn `astronomy-engine` giấy phép **MIT**, được đóng gói sau adapter nội bộ) kết hợp quy tắc lịch pháp Việt Nam chuẩn **`UTC+7`** (`Quyết định 121-CP` & `134/2002/QĐ-TTg`).
   - **Không** copy mã nguồn phi thương mại của Hồ Ngọc Đức (`amlich-hnd.js`) hoặc các port không rõ nguồn gốc; **không** dùng thư viện lịch Trung Quốc (`lunar-typescript`).
   - **Đối chiếu bắt buộc:** Trước khi khóa `C04`/`C05`, Engine phải pass 100% đối chiếu **Lớp 1 (NASA Sóc UT + 7h)**, **Lớp 2 (cross-check HKO + khác biệt VN/TQ)** và **Lớp 3 (Golden Fixtures từ tài liệu Việt Nam)**.
2. **Câu hỏi mở cần chốt ở `S02` (`ADR-005`, `ADR-006`) và Chủ dự án duyệt trước `G02`:**
   - **Phạm vi năm công bố thực tế:** Giữ toàn bộ `1900–2100` theo quy ước thống nhất `UTC+7` hiện đại (kèm ghi chú minh bạch về quy ước hồi tố trước `1968`/`1975`), hay thu hẹp dải công bố mặc định (ví dụ `1976–2100` hoặc `1950–2100`) nếu chưa đối chiếu đủ nguồn lịch sử miền Bắc/miền Nam giai đoạn `1900–1975`?
   - **Nhân thiên văn:** Chọn tự cài đặt 100% công thức Meeus (zero external dependency) hay cho phép `astronomy-engine` (MIT, VSOP87 chính xác cao hơn) làm dependency duy nhất được kiểm duyệt trong `packages/calendar-engine`? *(Sẽ lập trade-off chi tiết & ADR ở `S02`/`S03`.)*
