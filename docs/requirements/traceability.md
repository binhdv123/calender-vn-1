# Đặc tả Yêu cầu Chi tiết & Ma trận Truy vết — Lịch Việt

- **Task ID:** `A03`
- **Trạng thái:** `IN_REVIEW` (Bàn giao Reviewer Agent kiểm tra độc lập; các quyết định `TBD`/`Proposed` chuyển `A04` và Phase `S`/`U` xử lý theo gate)
- **Ngày lập:** 2026-12-17
- **Tài liệu gốc & tham chiếu bắt buộc:**
  - [MASTER_DESIGN.md](../MASTER_DESIGN.md) (Phiên bản 1.2 — Next.js Full-stack + TypeScript + MySQL)
  - [00-product-brief.md](../00-product-brief.md) (Đã được Chủ dự án duyệt tại `A01`, kèm 11 điều chỉnh phạm vi MVP)
  - [PLAN TASK.md](../PLAN%20TASK.md) (WBS `A01`–`X11`)
  - [AGENTS.md](../../AGENTS.md) & [.agents/rules/](../../.agents/rules/)

---

## 1. Mục đích & Phạm vi Điều chỉnh từ A01

Tài liệu này chuẩn hóa toàn bộ yêu cầu chức năng (`FR-01`–`FR-16`), tiêu chí nghiệm thu kiểm thử được (`AC-01`–`AC-07`), yêu cầu phi chức năng (`NFR-01`–`NFR-14`), màn hình (`SCR-00`–`SCR-11`), kịch bản kiểm thử (`TC-001`–`TC-023` + nhóm kiểm thử Engine), câu hỏi mở (`TBD`/`Proposed`), và tạo **ma trận truy vết hai chiều** phục vụ Phase `A04`, `S01`–`S15`, `U01`–`U13`, `G01`–`G02` và triển khai sau `G02`.

### 1.1 Quy ước kế thừa từ Quyết định A01 (Product Owner Approved)
Để bảo đảm nhất quán giữa [MASTER_DESIGN.md](../MASTER_DESIGN.md) v1.2 và [00-product-brief.md](../00-product-brief.md), các quy ước sau được áp dụng xuyên suốt ma trận:

| Hạng mục | Quy định chuẩn hóa cho MVP | Ghi chú truy vết |
|---|---|---|
| **Tên sản phẩm** | `Lịch Việt` (`Accepted`); domain & nhận diện đồ họa chốt sau (`TBD`) | `A01` / `ADR-015` |
| **Nền tảng & Kiến trúc** | Web-first responsive (`360px`–`1440px+`), **Next.js Full-stack + TypeScript strict + MySQL (Prisma)**, **Docker-first** | `A01` / `ADR-001`, `ADR-003`, `ADR-DB-001` |
| **Route Handlers `/api/v1`** | **In-Scope (`P0`)** cho tương tác browser same-origin qua cùng Server Services; Public API cho bên thứ ba là **`P3`** (`X10`) | `A01` / `ADR-API-001` |
| **Quy ước lịch & Múi giờ** | Gregorian (civil date), múi giờ `Asia/Ho_Chi_Minh` (`UTC+7`), tuần bắt đầu **Thứ Hai** | `A01` / `ADR-005`, `ADR-011` |
| **Phạm vi năm** | Mục tiêu `1900–2100`; **chỉ công bố phạm vi đã kiểm chứng** bằng bộ fixture độc lập | `A01` / `ADR-006` |
| **Tháng nhuận âm lịch** | Bắt buộc biểu diễn bằng `isLeapMonth: boolean`; **cấm dùng `month = 13`** | `.agents/rules/02-coding-and-calendar-data.md` |
| **FR-07 (Văn hóa ngày)** | **`P0*` có điều kiện** (Can Chi, tiết khí, 12 giờ hoàng đạo/hắc đạo): bắt buộc có Gate nguồn dữ liệu & fixture độc lập trước khi công bố | `A01` / `AC-07` / `ADR-008`, `ADR-016` |
| **Việc nên làm / kiêng kỵ** | Đã chuyển từ `FR-02`/`FR-07` MVP sang **`P1`** (hiện thuộc `FR-08` / `X01`), **không** render giả ở MVP | Quyết định `A01` |
| **Dark Mode & Cỡ chữ** | `FR-12`: Light Mode là **`P0`**, Dark Mode & tùy chọn cỡ chữ chuyển sang **`P1`** (`X04`) | Quyết định `A01` |
| **Loại trừ tuyệt đối** | Quản lý task, đặt lịch họp (meeting), habit tracker, todo, native mobile app, CMS/tài khoản/Redis/queue ở MVP | `00-product-brief.md` §3.1 |

---

## 2. Phân loại Yêu cầu Dữ liệu & Nguyên tắc Gate Nguồn

Mọi trường dữ liệu hiển thị trên UI hoặc trả về qua `/api/v1` phải thuộc đúng một trong các loại dữ liệu dưới đây:

| Mã loại dữ liệu | Tên loại dữ liệu | Nguồn gốc & Lưu trữ | Chính sách kiểm chứng & Fallback |
|---|---|---|---|
| **DATA-CORE** | **Dữ liệu lịch tính toán cốt lõi** (Ngày dương, thứ, ngày âm, tháng âm, `isLeapMonth`, grid tháng/năm) | Tính toán deterministic bởi `packages/calendar-engine` (pure TypeScript) dựa trên `SolarDate`/`LunarDate` + rule snapshot | Phải đạt 100% đối chiếu **fixture độc lập có nguồn** (không dùng round-trip tự kiểm chứng). Ngoài phạm vi hỗ trợ hoặc ngày sai trả `Result` lỗi (`INVALID_DATE`, `OUT_OF_SUPPORTED_RANGE`, `INVALID_LEAP_MONTH`, `INVALID_LUNAR_DAY`), **tuyệt đối không normalize hoặc bịa giá trị**. |
| **DATA-REF** | **Dữ liệu tham chiếu & Ngày lễ** (`RuleSource`, `RuleVersion`, `HolidayRule`, `HolidayOverride`, `HolidayOccurrence`) | File versioned trong repo (`draft`/`published` + provenance) import vào MySQL snapshot theo `ADR-DB-001` | Chỉ `published` rules có `sourceIds` hợp lệ mới được render public. Ngày lễ âm tính qua cùng engine. **Tách biệt** `public-holiday` (nghỉ chính thức có nguồn) với `commemoration`/`tradition`; **cấm suy đoán** lịch nghỉ bù. |
| **DATA-CULT** | **Dữ liệu văn hóa tham khảo có điều kiện (`FR-07`, `P0*`)** (Can Chi năm/tháng/ngày, Tiết khí, 12 giờ Hoàng đạo/Hắc đạo) | Rule snapshot có version & nguồn riêng (`ADR-008`), bọc trong kiểu `CulturalInfo<T>` | **Áp dụng Gate Nguồn Dữ liệu (`FR-07` Gate):** Nếu `status: "verified"` (đủ quy ước, `sourceIds`, fixture) → hiển thị kèm `sourceIds` + disclaimer tham khảo. Nếu thiếu nguồn → `status: "unavailable"`, **ẩn riêng phần chưa xác minh hoặc hiển thị thông báo đang xác minh**, **không làm hỏng `DATA-CORE`** và **cấm bịa dữ liệu**. |
| **DATA-STATIC** | **Nội dung biên tập tĩnh** (Giới thiệu phương pháp, danh sách nguồn, phiên bản rule, chính sách bảo mật/riêng tư) | Markdown/TS/config versioned gắn với `rulesVersion` và `sourceManifest` | Đồng bộ theo bản phát hành thực tế, không tuyên bố `"chính xác 100%"` nếu chưa kiểm chứng; không chèn logo/liên hệ/chính sách giả. |
| **DATA-STATE** | **Trạng thái hệ thống & runtime** (Clock `Asia/Ho_Chi_Minh`, URL state, error codes) | Server Clock Adapter (`Asia/Ho_Chi_Minh`), URL params/query, local form state | Clock server là nguồn duy nhất cho "Hôm nay"; client không tự lấy timezone máy để tính ngày chủ; lỗi backend sanitize, không lộ stack trace. |

---

## 3. Đặc tả Chuẩn hóa Yêu cầu Chức năng (FR), Trạng thái, Edge Case & AC Kiểm thử được

### 3.1 `FR-01` — Trang chủ "Hôm nay" (`P0` | `SCR-01` | `/`)

- **Mục tiêu:** Hiển thị ngay thông tin ngày hiện tại theo múi giờ Việt Nam mà không cần đăng nhập; cho phép điều hướng nhanh sang ngày liền kề, ngày bất kỳ và các màn hình chức năng MVP.
- **Loại dữ liệu:** `DATA-CORE` (`SolarDate`, `LunarDate`, `weekday`), `DATA-REF` (`holidays`), `DATA-CULT` (`canChi`, `solarTerm`, `auspiciousHours` nếu `verified`), `DATA-STATE` (Server Clock `Asia/Ho_Chi_Minh`).
- **Input:**
  - HTTP `GET /` (không yêu cầu params, không cần session/auth).
  - Server Clock Adapter cung cấp `todaySolar: SolarDate` theo `Asia/Ho_Chi_Minh` (`UTC+7`).
  - Active `rulesVersion` từ `RuleRepository` (MySQL / snapshot).
  - Tương tác client: chuyển tháng trong mini-grid (nếu hỗ trợ xem tháng khác ở home theo `MASTER_DESIGN.md` §12), bấm Hôm qua/Ngày mai/Chọn ngày, hoặc gọi `GET /api/v1/calendar/today`.
- **Output:**
  - `DayInfo` cho ngày hôm nay tại Việt Nam (`solar`, `lunar` kèm nhãn tháng nhuận nếu `isLeapMonth === true`, `weekday`, `holidays`, `canChi`, `solarTerm`, `auspiciousHours`, `rulesVersion`).
  - `MonthGrid` rút gọn của tháng hiện tại (hoặc tháng đang xem trên mini-grid desktop/mobile) với tuần bắt đầu **Thứ Hai** (`T2`–`CN`).
  - Danh sách sự kiện/ngày lễ sắp tới hoặc trong ngày (nếu có) có link tới `/lich-ngay/YYYY-MM-DD`.
  - Liên kết điều hướng chính: `Hôm nay` (`/`), `Lịch tháng`, `Lịch năm`, `Đổi ngày`, `Ngày lễ`, `Xem chi tiết ngày` (`/lich-ngay/YYYY-MM-DD`), và `Giới thiệu/Nguồn/Chính sách`.
- **Trạng thái (States):**
  - `SSR Valid`: Hiển thị đầy đủ dương/âm, thứ, sự kiện (hoặc thông báo không có lễ), mini-grid.
  - `Cultural Unavailable`: `DATA-CORE` hiển thị bình thường; khối `FR-07` (`canChi`/`solarTerm`/`auspiciousHours`) ẩn từng phần chưa xác minh hoặc hiển thị trạng thái đang xác minh.
  - `No Holiday`: Hiển thị thông điệp trung lập ("Không có ngày lễ trong danh sách."), không coi là lỗi.
  - `Midnight Rollover`: Khi qua `00:00` `Asia/Ho_Chi_Minh`, trang `/` chuyển sang ngày mới khi refresh, focus tab, hoặc cơ chế đồng bộ thiết kế ở `S13`.
  - `Engine / Server Error`: Hiển thị trạng thái fallback an toàn ("Chưa thể tải dữ liệu lịch. Vui lòng thử lại."), nút retry, log mã lỗi nội bộ; **không render ngày âm giả**.
- **Edge Cases:**
  1. Thiết bị người dùng đặt timezone khác (vd: `America/Los_Angeles` UTC-8 hoặc `UTC+0`) lúc `23:30` hoặc `00:15` giờ VN → vẫn hiển thị đúng ngày theo `Asia/Ho_Chi_Minh`.
  2. Cache CDN/ISR/Next.js trước `23:59:59` VN và request sau `00:00:00` VN → TTL trang chủ không được giữ dữ liệu hôm qua qua nửa đêm VN.
  3. Mini-grid ở `/` chuyển sang xem tháng khác → không làm sai lệch hero "Hôm nay", có nhãn rõ tháng đang xem và CTA về `/lich-thang/YYYY/MM`.
  4. Người dùng chọn ngày khác ở bộ chọn ngày hoặc bấm Hôm qua/Ngày mai → điều hướng sang `/lich-ngay/YYYY-MM-DD`, **không** giữ URL `/` cho ngày không phải hôm nay.
  5. Ngày hôm nay rơi vào tháng nhuận âm lịch → hiển thị rõ nhãn `"Tháng X nhuận"`.
- **AC chuẩn hóa kiểm thử được (`AC-01`):**
  - `AC-01.1`: Truy cập `/` không cần đăng nhập; nội dung SSR HTML trả về ngày dương, thứ, ngày âm khớp với ngày hiện tại tại `Asia/Ho_Chi_Minh`, kể cả khi browser/OS dùng timezone khác (`TC-001`, `TC-017`).
  - `AC-01.2`: Chuyển sang ngày khác (chọn ngày / hôm qua / ngày mai) điều hướng tới `/lich-ngay/YYYY-MM-DD` và cập nhật nhất quán toàn bộ thông tin phụ thuộc ngày (`TC-004`).
  - `AC-01.3`: Khi vượt qua `00:00` `Asia/Ho_Chi_Minh`, trang `/` tự cập nhật sang ngày mới (khi refresh/focus hoặc theo cơ chế `S13`), trong khi trang `/lich-ngay/YYYY-MM-DD` cố định giữ nguyên ngày trên URL (`TC-021`).
  - `AC-01.4`: Toàn bộ liên kết tới chi tiết ngày, lịch tháng, lịch năm, đổi ngày, ngày lễ, giới thiệu/chính sách đều hoạt động thật, không có link rỗng (`TC-002`, `TC-013`).

---

### 3.2 `FR-02` — Lịch ngày chi tiết (`P0` | `SCR-02` | `/lich-ngay/YYYY-MM-DD`)

- **Mục tiêu:** Cung cấp trang chi tiết có URL canonical chia sẻ được cho một ngày dương lịch cụ thể trong phạm vi hỗ trợ.
- **Loại dữ liệu:** `DATA-CORE`, `DATA-REF`, `DATA-CULT` (`P0*`).
- **Input:**
  - Path param `date` chuẩn ISO `YYYY-MM-DD` (ví dụ `/lich-ngay/2026-12-17`).
  - API tương ứng: `GET /api/v1/calendar/days/{date}`.
- **Output:**
  - `DayInfo` đầy đủ: ngày dương lớn + thứ, ngày âm + chỉ báo tháng nhuận (`isLeapMonth`), danh sách `holidays` trong ngày, link về `/lich-thang/YYYY/MM` và `/lich-ngay/{prev}` / `/lich-ngay/{next}`, nút `Hôm nay`, date picker, nút `Sao chép liên kết`.
  - Khối văn hóa tham khảo (`FR-07`, nếu `verified`): Can Chi năm/tháng/ngày, tiết khí, bảng 12 giờ hoàng đạo/hắc đạo theo ngày dân dụng, kèm `sourceIds` và câu disclaimer chuẩn.
- **Trạng thái (States):**
  - `Valid Day`: Render đầy đủ DTO, canonical URL, metadata SEO riêng cho ngày.
  - `Boundary Day`: Tại ngày đầu tiên (`minSolarYear-01-01`) disable nút `Ngày trước`; tại ngày cuối cùng (`maxSolarYear-12-31`) disable nút `Ngày sau`.
  - `Invalid Date / Format`: Path sai định dạng (`2026-2-3`, `abc`, `2026-02-31`, `2023-02-29`) → trả `404` hoặc trang hướng dẫn hợp lệ (`SCR-07`), **tuyệt đối không tự sửa/normalize** sang `2026-03-03`.
  - `Out of Supported Range`: Năm hợp lệ về lịch Gregorian nhưng ngoài `[minSolarYear, maxSolarYear]` → hiển thị trang/trạng thái vượt phạm vi hỗ trợ (`SCR-07`), nêu rõ range hỗ trợ và link quay về.
  - `Cultural Unavailable`: Ẩn hoặc hiện placeholder an toàn cho từng phần `FR-07` thiếu nguồn; khối dương/âm và lễ vẫn hiển thị đầy đủ.
  - `Copy Success / Failure`: "Đã sao chép." chỉ hiện khi `navigator.clipboard` thành công; nếu thất bại hiện "Không thể sao chép tự động. Bạn có thể sao chép liên kết." kèm text/link chọn được.
- **Edge Cases:**
  1. Ngày 29/02 của năm nhuận dương lịch (2024, 2000) hợp lệ; năm không nhuận (2026, 1900 — chú ý 1900 không phải năm nhuận Gregorian!) trả invalid/404.
  2. Chuyển `Ngày trước` từ `01/01/YYYY` sang `31/12/(YYYY-1)` và `Ngày sau` từ `31/12/YYYY` sang `01/01/(YYYY+1)`.
  3. Ngày thuộc tháng nhuận âm lịch (`isLeapMonth = true`) hiển thị rõ phân biệt với tháng thường.
  4. Truy cập lại qua deep link hoặc tải lại trang (`F5`) / Back / Forward trình duyệt.
  5. Mục *"việc nên làm / kiêng kỵ"* nhắc trong mô tả sơ bộ `MASTER_DESIGN.md` §12 không xuất hiện ở MVP vì đã chuyển sang `P1` theo Quyết định `A01`.
- **AC chuẩn hóa kiểm thử được (`AC-02`):**
  - `AC-02.1`: Xử lý chính xác ngày đầu/cuối tháng, chuyển năm, năm nhuận dương lịch (chia hết cho 4, quy tắc thế kỷ 100/400) và tháng nhuận âm lịch (`TC-002`, `TC-004`).
  - `AC-02.2`: Nút `Ngày trước` / `Ngày sau` bị vô hiệu hóa đúng tại hai đầu `[minSolarYear, maxSolarYear]` (`TC-003`).
  - `AC-02.3`: URL nhập ngày sai định dạng hoặc ngày không tồn tại (như `2026-02-30`, `1900-02-29`) trả HTTP `404` / thông báo rõ ràng có hướng dẫn hồi phục, **không tự động normalize sang ngày khác** (`TC-003`).
  - `AC-02.4`: Khi dữ liệu `FR-07` ở trạng thái `unavailable`, chỉ khối văn hóa bị ẩn/báo trạng thái phù hợp; ngày dương/âm, thứ và điều hướng vẫn hoạt động (`TC-012`).
  - `AC-02.5`: Deep link, Back/Forward, Reload giữ đúng ngày trên URL và không tự đổi khi qua nửa đêm VN (`TC-002`, `TC-013`, `TC-021`).

---

### 3.3 `FR-03` — Lịch tháng (`P0` | `SCR-03` | `/lich-thang/YYYY/MM`)

- **Mục tiêu:** Hiển thị lưới lịch 7 cột theo tháng dương lịch (kèm ngày âm ở từng ô) để quét nhanh và xem preview chi tiết ngày.
- **Loại dữ liệu:** `DATA-CORE` (`MonthGrid`, `MonthCell`, `LunarDate`), `DATA-REF` (`holidays`), `DATA-CULT` (`canChi` cho `DayDetailPanel` nếu `verified`).
- **Input:**
  - Path params `year` (`YYYY`), `month` (`MM` hai chữ số `01`..`12`); optional query `?day=DD` cho ngày đang chọn trên panel.
  - Non-canonical path như `/lich-thang/2026/2` → chính sách xử lý chốt ở `S12` (redirect `301`/`308` về `/lich-thang/2026/02`, không sửa ngày sai như `/lich-thang/2026/13`).
  - API: `GET /api/v1/calendar/months/{year}/{month}`.
- **Output:**
  - `MonthGrid`: 7 cột **Thứ Hai → Chủ nhật** (`T2`–`CN`), số tuần vừa đủ hiển thị tháng (`4`–`6` hàng), gồm các ô trong tháng và ô tháng liền kề (subdued).
  - Mỗi ô chứa: số ngày dương (chính), số ngày âm (phụ), ngày `1` âm lịch ghi kèm tên tháng + chỉ báo nhuận nếu `isLeapMonth === true`, chỉ dấu ngày lễ (không chỉ bằng màu sắc), trạng thái `today`, `selected`, `outside-month`, `disabled` (nếu ô liền kề vượt range hỗ trợ).
  - `DayDetailPanel` (desktop bên cạnh lưới; mobile bên dưới lưới) hiển thị thông tin ngày đang chọn + CTA `"Xem chi tiết ngày"` (`/lich-ngay/YYYY-MM-DD`).
  - Điều hướng: tháng trước/sau, Month/Year picker, nút về tháng hiện tại (`Hôm nay`), danh sách sự kiện trong tháng.
- **Trạng thái (States):**
  - `Default Month`: Chọn mặc định `today` nếu đang xem tháng hiện tại; chọn ngày `1` (hoặc `?day=DD` hợp lệ) nếu xem tháng khác *(quy tắc chuyển tháng xem `TBD-04`)*.
  - `Selected != Today`: Trạng thái `today` (vòng viền/nhãn "Hôm nay") và `selected` (nền/tương phản khác) phân biệt độc lập, có thể đồng thời hoặc tách rời.
  - `Adjacent Month Cell`: Ô tháng trước/sau bị làm dịu (subdued); bấm vào chuyển sang tháng tương ứng (hoặc disable nếu vượt `[minSolarYear, maxSolarYear]`).
  - `Leap Month Indicator`: Tháng có ngày `1` âm thuộc tháng nhuận phải ghi rõ nhãn nhuận (kèm tooltip/text đọc được, không chỉ dùng màu).
- **Edge Cases:**
  1. Tháng có 28, 29, 30, 31 ngày và mọi vị trí thứ đầu tuần từ T2 đến CN (bao gồm tháng bắt đầu vào Chủ nhật kéo dài 6 hàng tuần như tháng 31 ngày bắt đầu T7/CN).
  2. Tháng 01/minSolarYear (ô liền kề đầu lưới thuộc `minSolarYear - 1`) và tháng 12/maxSolarYear (ô liền kề cuối lưới thuộc `maxSolarYear + 1`) → các ô vượt phạm vi hỗ trợ phải `disabled` và không link sang ngày ngoài range.
  3. Query `?day=31` trên tháng chỉ có 30 ngày hoặc `?day=abc` → xử lý an toàn theo `S12` (fallback/400/validation, không âm thầm đổi thành ngày khác gây hiểu nhầm).
  4. Viewport `360px`/`390px`: giữ đủ **7 cột** đọc được, không tràn ngang trang; tên ngày lễ không phụ thuộc hover tooltip trên mobile.
- **AC chuẩn hóa kiểm thử được (`AC-03`):**
  - `AC-03.1`: Đúng số ngày (`28`–`31`), đúng thứ đầu tháng với tuần bắt đầu Thứ Hai, không lặp ngày, không mất ngày (`TC-006`).
  - `AC-03.2`: Ngày 1 âm hiển thị kèm tháng; tháng nhuận có chỉ báo rõ; ô tháng liền kề hoạt động nhất quán (chuyển tháng hoặc `disabled` khi vượt range) (`TC-006`).
  - `AC-03.3`: Trạng thái `today`, `selected`, `holiday`, `outside-month` phân biệt bằng nhiều dấu hiệu (viền/nền/label/`aria-*`), không chỉ dựa vào màu đỏ/xanh (`TC-005`).
  - `AC-03.4`: Điều hướng hoàn toàn bằng bàn phím (Tab, Enter/Space, phím mũi tên nếu dùng ARIA grid) với `aria-label` đầy đủ; mobile `360px`/`390px` giữ 7 cột không tràn ngang (`TC-014`, `TC-015`).

---

### 3.4 `FR-04` — Lịch năm (`P0` | `SCR-04` | `/lich-nam/YYYY`)

- **Mục tiêu:** Cung cấp cái nhìn tổng quan 12 tháng trong một năm dương lịch, làm nổi bật ngày hôm nay và các mốc lễ chính để nhảy nhanh sang lịch tháng.
- **Loại dữ liệu:** `DATA-CORE` (`YearOverview`: 12 mini-grids), `DATA-REF` (`holidays` tóm tắt trong năm).
- **Input:**
  - Path param `year` (`YYYY` 4 chữ số trong `[minSolarYear, maxSolarYear]`).
  - API: `GET /api/v1/calendar/years/{year}`.
- **Output:**
  - 12 mini-months (Tháng 1 đến Tháng 12) với tiêu đề tháng là link trực tiếp tới `/lich-thang/YYYY/MM`.
  - Ô ngày dương + marker hôm nay (nếu năm đang xem là năm hiện tại) + marker ngày lễ chính; không nhồi ngày âm/mô tả dài nếu gây vỡ layout.
  - Điều hướng: Năm trước (`‹`), chọn năm (`YearPicker`), Năm sau (`›`), nút `Năm nay`, và khối tổng hợp ngày lễ chính trong năm + link `/ngay-le/YYYY`.
- **Trạng thái (States):**
  - `Valid Year` (năm thường vs năm nhuận).
  - `Boundary Year`: Disable `Năm trước` ở `minSolarYear` và `Năm sau` ở `maxSolarYear`.
  - `Invalid / Out of Range Year`: Trả 404/out-of-range (`SCR-07`).
- **Edge Cases:**
  1. Năm nhuận (2024) có ngày 29/02; năm thường (2026, 1900, 2100) tháng 2 dừng ở 28.
  2. Không tạo 365+ `<button>` / tab stop thừa làm nghẽn keyboard navigation (mỗi tháng là link tiêu đề tới `/lich-thang/YYYY/MM`, nếu cho chọn ngày thì phải tuân thủ roving tabindex hoặc anchor có cấu trúc ở `U07`).
  3. Tính toán ở mức `YearOverview` tối thiểu, tránh N+1 tính đầy đủ `CulturalInfo`/giờ tốt cho cả 365/366 ngày.
  4. Responsive: desktop 3–4 cột, tablet 2 cột, mobile 1 cột ở `360px` (hoặc 2 cột nếu đạt readability & touch target tại `U07`), không tràn ngang.
- **AC chuẩn hóa kiểm thử được (`AC-04`):**
  - `AC-04.1`: Hiển thị đủ 12 tháng theo thứ tự 1–12, không trùng, không thiếu; năm nhuận có 29/02 và năm thường không có 29/02 (`TC-007`).
  - `AC-04.2`: URL `/lich-nam/YYYY` khôi phục đúng năm khi reload/Back/Forward; chọn tháng mở đúng `/lich-thang/YYYY/MM` (`TC-013`).
  - `AC-04.3`: Kiểm soát số tab stop hợp lý cho keyboard và không tràn ngang trên viewport `360px`–`1440px` (`TC-014`, `TC-015`, `TC-016`).

---

### 3.5 `FR-05` — Đổi ngày âm – dương hai chiều (`P0` | `SCR-05` | `/doi-ngay-am-duong`)

- **Mục tiêu:** Cho phép chuyển đổi chính xác hai chiều giữa ngày dương lịch và ngày âm lịch Việt Nam, xử lý rõ ràng tháng nhuận và nhập liệu sai.
- **Loại dữ liệu:** `DATA-CORE` (`solarToLunar`, `lunarToSolar`, `getLunarMonthOptions`, `validateSolarDate`, `validateLunarDate`), `DATA-CULT` (`canChi` nếu `verified` ở kết quả).
- **Input:**
  - Chiều 1 (**Dương → Âm**): `day`, `month` (1..12), `year` (`[minSolarYear, maxSolarYear]`). API: `GET /api/v1/calendar/convert/solar-to-lunar?date=YYYY-MM-DD`.
  - Chiều 2 (**Âm → Dương**): `day` (1..30), `month` (1..12), `year`, **`isLeapMonth: boolean`** (0/1, bắt buộc rõ ràng — chỉ chọn tháng nhuận khi năm âm đó có tháng nhuận tương ứng). API: `GET /api/v1/calendar/convert/lunar-to-solar?year=...&month=...&day=...&isLeapMonth=0|1` và `GET /api/v1/calendar/lunar-months/{year}`.
- **Output:**
  - Dương → Âm: Ngày âm, tháng âm, năm âm, **trạng thái tháng thường / tháng nhuận** rõ ràng, thứ, thông tin ngày liên quan, nút `Xem lịch ngày` (`/lich-ngay/YYYY-MM-DD`) và nút `Sao chép`.
  - Âm → Dương: Ngày dương tương ứng (`YYYY-MM-DD`), thứ, chỉ dẫn tháng âm đã đổi, nút `Xem lịch ngày` và `Sao chép`.
  - Lỗi validation gắn trực tiếp tại trường nhập (`fields`), giữ nguyên input người dùng, thông báo tiếng Việt thân thiện.
- **Trạng thái (States):**
  - `Idle / Initial`: Form sẵn sàng ở tab Dương → Âm (hoặc Âm → Dương).
  - `Submitting / Loading`: Chờ response từ `/api/v1/calendar/convert/...` (có timeout/xử lý lỗi rõ).
  - `Valid Result`: Hiển thị kết quả mới + `aria-live` announce có kiểm soát không làm mất focus.
  - `Stale Result Cleared/Marked`: Khi người dùng sửa bất kỳ giá trị input hoặc đổi tab chiều chuyển đổi, kết quả cũ **phải được xóa hoặc đánh dấu rõ không còn khớp input mới** để tránh hiểu nhầm.
  - `Field Validation Error`: Ngày/tháng/năm không hợp lệ, ngày 30 ở tháng âm thiếu, tháng nhuận không tồn tại trong năm đó, hoặc vượt phạm vi hỗ trợ → focus tới lỗi khi submit.
  - `API Error`: Lỗi 5xx/timeout → thông báo thử lại, **không tự tính bằng logic dự phòng khác ở client**.
- **Edge Cases:**
  1. Nhập `31/02/2026` hoặc `29/02/2025` (Dương → Âm): **báo lỗi `INVALID_DATE`**, tuyệt đối **không tự động đổi thành `03/03` hay `01/03`**.
  2. Âm → Dương với tháng nhuận: ví dụ năm có tháng 6 nhuận → phân biệt hai lựa chọn tách biệt `"Tháng 6"` (`isLeapMonth=false`) và `"Tháng 6 nhuận"` (`isLeapMonth=true`); không dùng `month = 13`.
  3. Đổi năm âm khi đang chọn tháng nhuận → nếu năm mới không có tháng nhuận đó, xóa/đánh dấu lỗi lựa chọn cũ thay vì âm thầm ép sang tháng thường.
  4. Nhập ngày `30` âm cho tháng âm chỉ có `29` ngày → trả lỗi `INVALID_LUNAR_DAY` ("Ngày này không tồn tại trong tháng âm đã chọn").
  5. Ngày âm thuộc năm biên (`minSolarYear`/`maxSolarYear`) mà ngày dương quy đổi vượt ra ngoài phạm vi năm dương hỗ trợ → trả lỗi `OUT_OF_SUPPORTED_RANGE` thay vì trả kết quả chưa kiểm chứng.
  6. Kiểm chứng bằng **cả** tính chất round-trip (`Dương → Âm → Dương`, `Âm → Dương → Âm`) **và bộ fixture độc lập có nguồn** (`AC-05` cập nhật ở `A01`).
- **AC chuẩn hóa kiểm thử được (`AC-05`):**
  - `AC-05.1`: Chuyển đổi hai chiều khớp **bộ fixture độc lập có nguồn** (Tết, tháng nhuận, đầu/cuối tháng âm, giao năm) và thỏa round-trip (`TC-008`, `TC-009`).
  - `AC-05.2`: Tháng nhuận sử dụng cờ `isLeapMonth` tách biệt hoàn toàn với tháng thường; chọn tháng nhuận không tồn tại hoặc ngày 30 ở tháng âm 29 ngày bị reject bằng thông báo lỗi rõ (`TC-009`, `TC-010`).
  - `AC-05.3`: Không tự động normalize ngày dương sai (như `31/02`); lỗi hiển thị ngay cạnh trường và focus về lỗi khi submit (`TC-010`, `TC-014`).
  - `AC-05.4`: Thay đổi input/tab xóa hoặc đánh dấu vô hiệu kết quả cũ tránh hiểu nhầm; nút `Xem lịch ngày` và `Sao chép` phản ánh đúng kết quả hợp lệ hiện tại (`TC-008`, `TC-010`).

---

### 3.6 `FR-06` — Ngày lễ & Sự kiện theo năm (`P0` | `SCR-06` | `/ngay-le`, `/ngay-le/YYYY`)

- **Mục tiêu:** Liệt kê danh sách ngày lễ, ngày kỷ niệm và ngày truyền thống theo từng năm dương lịch; liên kết trực tiếp tới lịch ngày và minh bạch nguồn dữ liệu.
- **Loại dữ liệu:** `DATA-REF` (`HolidayRule`, `HolidayOverride`, `HolidayOccurrence`, `RuleSource`) + `DATA-CORE` (quy đổi ngày âm sang ngày dương bằng cùng Calendar Engine).
- **Input:**
  - Route `/ngay-le` (năm hiện tại theo `Asia/Ho_Chi_Minh`) hoặc `/ngay-le/YYYY`.
  - Filter danh mục trên UI: `Tất cả` | `Ngày lễ` (`public-holiday`) | `Kỷ niệm` (`commemoration`) | `Truyền thống` (`tradition`).
  - API: `GET /api/v1/calendar/holidays/{year}`.
- **Output:**
  - Danh sách `HolidayOccurrence[]` đã sắp xếp theo ngày dương lịch (tie-break ổn định), nhóm theo tháng, hiển thị ngày dương, ngày âm tương ứng, tên sự kiện, nhãn phân loại (`category`), link tới `/lich-ngay/YYYY-MM-DD`, nguồn dữ liệu (`sourceIds`) và ghi chú phân biệt ngày kỷ niệm/truyền thống với lịch nghỉ.
- **Trạng thái (States):**
  - `Valid List`: Có dữ liệu hiển thị theo nhóm tháng.
  - `Filtered Empty`: Không có sự kiện khớp bộ lọc → hiển thị EmptyState + nút `"Xóa bộ lọc"`.
  - `No Official Holiday Override`: Hiển thị các ngày cố định theo nguồn đã duyệt + ghi chú rõ chưa có công bố lịch nghỉ bổ sung/nghỉ bù cho năm đó (không đoán `"nghỉ X ngày"`).
  - `Invalid / Out of Range Year`: Trả 404/out-of-range (`SCR-07`).
- **Edge Cases:**
  1. Một ngày dương lịch có nhiều hơn 1 sự kiện (trùng lễ dương và lễ âm trong cùng năm) → không ghi đè mất sự kiện, thứ tự sort ổn định.
  2. Ngày lễ âm (ví dụ 10/3 âm Giỗ Tổ Hùng Vương, 15/8 âm Trung Thu) trong năm có tháng nhuận → áp dụng `leapMonthPolicy` (mặc định `regular-only` trừ khi nguồn văn hóa quy định khác), **không lặp sai 2 lần vào tháng nhuận**.
  3. Lễ cuối năm âm lịch (Tết Nguyên đán có thể rơi vào tháng 1 hoặc tháng 2 dương; ngày 23 tháng Chạp có thể rơi vào tháng 1 dương năm sau) → năm dương `YYYY` hiển thị đúng các ngày dương nằm trong năm `YYYY`.
  4. Sự kiện `draft` chưa duyệt không được phép xuất hiện công khai.
- **AC chuẩn hóa kiểm thử được (`AC-06`):**
  - `AC-06.1`: Mọi ngày lễ âm đều được quy đổi sang ngày dương bằng cùng `packages/calendar-engine` và khớp fixture theo năm (`TC-011`).
  - `AC-06.2`: Chuyển năm hoặc đổi bộ lọc cập nhật đúng danh sách; hỗ trợ empty state có nút `"Xóa bộ lọc"` (`TC-011`).
  - `AC-06.3`: Phân biệt rõ 3 nhóm (`public-holiday`, `commemoration`, `tradition`); **không gắn nhãn "ngày nghỉ chính thức" và không suy đoán ngày nghỉ bù** cho dữ liệu chưa có nguồn chính thức (`TC-011`).

---

### 3.7 `FR-07` — Can Chi, Tiết khí, Giờ Hoàng đạo (`P0*` có điều kiện | `SCR-01`, `SCR-02`)

- **Mục tiêu:** Cung cấp thông tin Can Chi, tiết khí và 12 giờ hoàng đạo/hắc đạo khi và chỉ khi có bộ quy tắc xác định, nguồn đáng tin cậy và fixture đối chiếu độc lập; tuyệt đối minh bạch tính chất văn hóa tham khảo.
- **Loại dữ liệu:** `DATA-CULT` (`CulturalInfo<CanChi>`, `CulturalInfo<SolarTerm>`, `CulturalInfo<HourRange[]>`).
- **GATE NGUỒN DỮ LIỆU BẮT BUỘC (`FR-07 Data Source Gate`):**
  1. **Điều kiện mở khóa công bố (`verified`):** Trước khi đưa vào production (`S01`, `S04`, `C07`–`C09`, `G02`), mỗi thành phần con (`Can Chi`, `Tiết khí`, `Giờ hoàng đạo/hắc đạo`) **phải độc lập đạt đủ 4 điều kiện**:
     - (a) Tài liệu quy ước & công thức xác định rõ ràng (không trộn lẫn trường phái, ví dụ: mốc chuyển Can Chi năm dùng Tết âm hay Lập Xuân; Can Chi tháng dùng tháng âm hay tiết khí; cách xử lý giờ Tý `23:00–01:00` qua nửa đêm).
     - (b) Nguồn tham chiếu & license hợp lệ được ghi trong `RuleSource` (`sourceIds`, `rulesVersion`).
     - (c) Bộ **fixture độc lập có nguồn** và test biên (chuyển ngày, chuyển tiết khí trong ngày, giao năm, giờ Tý qua nửa đêm) pass 100%.
     - (d) Được review ở `S04`/`S15` và Chủ dự án phê duyệt trong `G02`.
  2. **Cơ chế Fallback khi chưa đủ nguồn (`unavailable`):** Nếu bất kỳ thành phần con nào chưa đạt đủ 4 điều kiện trên tại thời điểm release:
     - Engine trả `{ status: "unavailable", reason: ... }` cho riêng thành phần đó.
     - UI (`SCR-01`, `SCR-02`) **ẩn riêng phần chưa xác minh hoặc hiển thị trạng thái trung lập** ("Thông tin này đang được xác minh."), **không bịa giá trị mặc định giả**, và **không làm lỗi hay ẩn dữ liệu lịch dương/âm lõi**.
     - Chủ dự án phải phê duyệt rõ phạm vi `FR-07` bị defer/ẩn một phần tại `A04`/`S04`/`G02` (`ADR-016`).
  3. **Phạm vi đã cắt khỏi `FR-07` MVP:** Nội dung **"Việc nên làm / kiêng kỵ"** đã chuyển sang `P1` (`FR-08`/`X01`) theo Quyết định `A01`, không thuộc Gate này ở MVP.
- **Input / Output / States / Edge Cases:**
  - **Input:** `SolarDate` (+ `LunarDate` / thông số thiên văn từ Engine theo `S04`), `rulesVersion`, múi giờ `Asia/Ho_Chi_Minh`.
  - **Output:** `canChi` (`year`, `month`, `day`), `solarTerm` (`name`, `transitionAt?`), `auspiciousHours` (mảng `HourRange`: `startMinute` `0..1439`, `endMinuteExclusive <= 1440`, `label`, `type: "good" | "other"`), kèm `sourceIds` và disclaimer bắt buộc: *"Thông tin ngày tốt, giờ tốt dựa trên quan niệm văn hóa dân gian, chỉ mang tính tham khảo."*
  - **Edge Cases:**
    1. Giờ Tý (`23:00–01:00`) cắt qua nửa đêm `00:00`: phải mô hình hóa rõ hai đoạn trong ngày dân dụng (`00:00–01:00` và `23:00–24:00`) hoặc quy ước được chốt ở `S04` mà không tạo `endMinuteExclusive > 1440` hay khoảng giờ chồng chéo.
    2. Ngày có thời điểm chuyển tiết khí (ví dụ Lập Xuân, Đông Chí lúc `14:22` UTC+7): phân định rõ hiển thị `"tiết khí hiện tại"` vs `"ngày bắt đầu tiết khí"` theo ngày dân dụng `UTC+7`.
    3. Chuyển năm tại giao thừa Tết Âm lịch vs Lập Xuân (khi áp dụng Can Chi năm/tháng): ghi rõ quy ước trong `S04`, không dùng lẫn hai quy ước cho cùng `rulesVersion`.
    4. Một thành phần `verified`, hai thành phần `unavailable` → chỉ render thành phần `verified`, hai thành phần còn lại xử lý theo fallback.
- **AC chuẩn hóa kiểm thử được (`AC-07`):**
  - `AC-07.1`: Mọi thành phần `FR-07` được công bố đều có quy ước nhất quán, `rulesVersion`, `sourceIds` hợp lệ và **fixture độc lập pass 100%** ở các điểm biên ngày/năm/tiết khí/giờ Tý (`TC-002`, `C07`–`C09`, `Q01`).
  - `AC-07.2`: Khi một hoặc toàn bộ `FR-07` trả `status: "unavailable"`, UI không hiển thị giá trị giả, không phá vỡ `DATA-CORE` (`TC-012`).
  - `AC-07.3`: Bắt buộc hiển thị nhãn tham khảo/disclaimer văn hóa dân gian tách biệt khỏi dữ liệu lịch lõi; không hiển thị *"việc nên làm / kiêng kỵ"* ở MVP (`TC-002`, `Q01`).

---

### 3.8 `FR-12` — Cài đặt trình bày (`P0` cho Light Mode | `P1` cho Dark Mode & Cỡ chữ)

- **Mục tiêu & Phạm vi MVP (`A01`):**
  - **In-Scope (`P0`):** Giao diện **Light Mode** hoàn chỉnh (nền kem/đỏ son/vàng đồng đề xuất ở `U02`), đạt độ tương phản WCAG 2.2 AA (`NFR-06`), hỗ trợ `200%` browser zoom và `prefers-reduced-motion` trên mọi màn hình `SCR-00`–`SCR-07`.
  - **Out-of-Scope MVP (`P1`):** Chuyển đổi Dark Mode và tùy chọn cỡ chữ (chỉ chuẩn bị semantic CSS tokens ở `U02`/`W01` nếu phù hợp, **không** bật UI toggle hoặc trang cài đặt ở MVP; chuyển sang `X04`).
- **AC chuẩn hóa kiểm thử được (`AC-12-MVP`):**
  - `AC-12.1`: Toàn bộ màn hình MVP render ở Light Mode đạt contrast WCAG 2.2 AA, không mất chức năng ở `200%` zoom, tôn trọng `prefers-reduced-motion` (`TC-022`).
  - `AC-12.2`: Không có nút/menu giả cho Dark Mode hay cài đặt cỡ chữ trong navigation MVP (`U01`, `W01`).

---

### 3.9 Yêu cầu hỗ trợ & Vận hành bắt buộc đi kèm MVP (`SCR-07` & `/api/v1`)

Mặc dù không đánh số `FR-xx` riêng trong bảng `FR-01`–`FR-16`, các yêu cầu sau là **bắt buộc (`P0`)** trong `MASTER_DESIGN.md` & `00-product-brief.md` và phải được truy vết để không bỏ sót màn hình/endpoint:

1. **`SCR-07` — Giới thiệu phương pháp, Nguồn, Chính sách & Trạng thái lỗi (`P0`):**
   - `/gioi-thieu`: Trình bày phương pháp tính lịch, phạm vi năm hỗ trợ thực tế đã xác minh, phiên bản `rulesVersion`, nguồn dữ liệu (`RuleSource[]`), giới hạn của nội dung tham khảo, kênh góp ý/báo lỗi (nếu chốt ở `A04`/`U10`).
   - `/chinh-sach`: Chính sách bảo mật & quyền riêng tư (MVP không yêu cầu tài khoản, không thu PII không cần thiết).
   - Trang lỗi `404` / `Invalid Date` / `Out-of-Range` / `Server Error`: thông báo tiếng Việt thân thiện, không lộ stack trace/SQL, có nút phục hồi thực tế (`Hôm nay`, `Lịch tháng`, `Đổi ngày`, hoặc `Thử lại`).
2. **Same-origin API Endpoints `/api/v1/calendar/*` & `/healthz` (`P0` theo `A01`):**
   - Phục vụ client interactions của web (`/api/v1/calendar/today`, `days/{date}`, `months/{year}/{month}`, `years/{year}`, `convert/solar-to-lunar`, `convert/lunar-to-solar`, `lunar-months/{year}`, `holidays/{year}`, `meta`, và `/healthz`), dùng chung Server Services & Engine với SSR, trả HTTP status chuẩn (`200`, `404`, `422`, `429`, `500`, `503`) không lộ thông tin nội bộ.

---

### 3.10 Tổng hợp Yêu cầu Ngoài phạm vi MVP (`FR-08`–`FR-16`, `P1`/`P2`/`P3`)

| FR | Chức năng | Ưu tiên | Màn hình dự kiến | Điều kiện mở khóa sau MVP | Task Backlog liên kết |
|---|---|---|---|---|---|
| `FR-08` | Xem ngày tốt (theo mục đích + việc nên làm/kiêng kỵ) | `P1` | `SCR-08` | Xong lõi MVP; có bộ quy tắc & nguồn đã duyệt; disclaimer rõ | `X01` |
| `FR-09` | Đếm ngược Tết & sự kiện | `P1` | `SCR-09` | Xong lõi MVP; nguồn mốc ngày & giờ VN chính xác | `X02` |
| `FR-10` | Văn khấn | `P1` | `SCR-10` | Có quyền tác giả/tự biên soạn hợp pháp; quy trình biên tập | `X03` |
| `FR-11` | Phong tục, con giáp, ngũ hành | `P1`/`P2` | `SCR-11` | Nguồn tham khảo rõ ràng, ghi rõ quan niệm văn hóa | `X03` |
| `FR-12` (mở rộng) | Dark Mode & tùy chọn cỡ chữ | `P1` | Chung | Audit contrast dark tokens, không flash SSR | `X04` |
| `FR-13` | Thời tiết theo địa phương | `P2` | `TBD` | Chốt nguồn API, độ mới dữ liệu, quyền vị trí/riêng tư | `X09` |
| `FR-14` | Nhắc lịch âm/dương | `P2` | `TBD` | Đã mở DB/User (`X05`–`X07`), xử lý ngày 30 tháng thiếu & tháng nhuận | `X08` |
| `FR-15` | Tài khoản người dùng & CMS | `P2` | `TBD` | Chốt `X05`–`X06` (Auth/RBAC/Audit/PII) | `X05`, `X06`, `X07` |
| `FR-16` | Trợ lý AI lịch & văn hóa | `P3` | `TBD` | Chỉ đọc từ Engine & nguồn verified, không tự bịa ngày | `X11` |
| *(Ngoài FR)* | Native Mobile App & Public API bên thứ ba | `P3` | — | Phê duyệt roadmap mới, tách plan riêng | `X10` |

> **Ràng buộc điều hướng MVP:** Không được đặt bất kỳ liên kết, tab hay nút giữ chỗ (placeholder) nào trong App Shell (`SCR-00`) dẫn tới `SCR-08`–`SCR-11` hay tính năng `P1`/`P2`/`P3` trong suốt quá trình triển khai MVP.

---

## 4. Ma trận Truy vết Hai chiều

### 4.1 Bảng 1 — Ma trận Truy vết FR → AC → SCR → API → UX Flow → NFR → TC → WBS

| FR | Ưu tiên | AC chuẩn hóa | Màn hình (`SCR`) | Route / Endpoint liên quan | UX Flow | NFR chính | Test Case (`TC` / Engine) | WBS Task (`S`/`U`/`C`/`W`/`Q`) |
|---|---|---|---|---|---|---|---|---|
| `FR-01` | `P0` | `AC-01.1`–`AC-01.4` | `SCR-01` (`+ SCR-00`) | `/`<br>`GET /api/v1/calendar/today` | `UX-F01` | `NFR-01`, `02`, `03`, `04`, `05`, `06`, `07`, `13` | `TC-001`, `002`, `004`, `013`, `015`, `016`, `017`, `020`, `021` + *Injected clock* | `S02`, `S11`–`S13`, `U01`, `U03`, `U04`, `W01`–`W06`, `Q02`, `Q04`–`Q07` |
| `FR-02` | `P0` | `AC-02.1`–`AC-02.5` | `SCR-02` (`+ SCR-07` khi lỗi) | `/lich-ngay/YYYY-MM-DD`<br>`GET /api/v1/calendar/days/{date}` | `UX-F02`, `UX-F08` | `NFR-01`, `03`, `06`, `07`, `10`, `11`, `13` | `TC-002`, `003`, `004`, `012`, `013`, `014`–`020` + *Gregorian*, *Boundary*, *Lunar* | `S02`, `S03`, `S11`–`S14`, `U05`, `W02`–`W04`, `W07`, `W14`, `Q02`, `Q05`–`Q08` |
| `FR-03` | `P0` | `AC-03.1`–`AC-03.4` | `SCR-03` | `/lich-thang/YYYY/MM`<br>`GET /api/v1/calendar/months/{year}/{month}` | `UX-F03`, `UX-F08` | `NFR-01`, `06`, `07`, `11`, `13` | `TC-005`, `006`, `013`, `014`, `015`, `016`, `017`, `018` + *Grid* | `S03`, `S11`–`S13`, `U06`, `C11`, `W05`, `W08`, `Q02`, `Q05`, `Q06` |
| `FR-04` | `P0` | `AC-04.1`–`AC-04.3` | `SCR-04` | `/lich-nam/YYYY`<br>`GET /api/v1/calendar/years/{year}` | `UX-F04`, `UX-F08` | `NFR-01`, `02`, `06`, `07`, `11` | `TC-007`, `013`, `014`, `015`, `016`, `017`, `018` + *Grid*, *Gregorian* | `S03`, `S11`–`S13`, `U07`, `C11`, `W05`, `W09`, `Q02`, `Q05`, `Q06` |
| `FR-05` | `P0` | `AC-05.1`–`AC-05.4` | `SCR-05` | `/doi-ngay-am-duong`<br>`GET /api/v1/calendar/convert/*`<br>`GET /api/v1/calendar/lunar-months/{year}` | `UX-F05`, `UX-F06`, `UX-F08` | `NFR-01`, `06`, `07`, `08`, `10`, `13` | `TC-008`, `009`, `010`, `014`, `015`, `016`, `020` + *Lunar conversion*, *Month leap*, *Round-trip*, *Boundary* | `S01`–`S03`, `S11`, `U08`, `C01`–`C05`, `W10`, `W11`, `Q01`, `Q03`, `Q05`, `Q06` |
| `FR-06` | `P0` | `AC-06.1`–`AC-06.3` | `SCR-06` (`+ SCR-01`/`02`/`03`/`04`) | `/ngay-le`, `/ngay-le/YYYY`<br>`GET /api/v1/calendar/holidays/{year}` | `UX-F07` | `NFR-01`, `03`, `06`, `07`, `11`, `13` | `TC-011`, `014`, `015`, `016`, `017`, `019` + *Holidays*, *Provenance* | `S05`, `S07`–`S12`, `F03`, `C06`, `U09`, `W12`, `Q01`, `Q03`, `Q05` |
| `FR-07` | `P0*` | `AC-07.1`–`AC-07.3` | `SCR-01`, `SCR-02` (và panel `SCR-03`) | Nhúng trong `DayInfo` (`/`, `/lich-ngay/*`, `/api/v1/calendar/days/*`) | `UX-F01`, `UX-F02` | `NFR-01`, `08`, `11`, `13` | `TC-002`, `012` + *Can Chi*, *Solar terms*, *Hours*, *Provenance* | `S01`, `S04`, `F03`, `C07`–`C10`, `W04`, `W06`, `W07`, `Q01`, `Q03` |
| `FR-12` (Light) | `P0` | `AC-12.1`–`AC-12.2` | `SCR-00`–`SCR-07` | Toàn bộ routes MVP | Tất cả UX-F MVP | `NFR-06`, `07`, `13`, `14` | `TC-015`, `016`, `022` | `U02`, `U03`, `U11`, `W01`, `Q05`, `Q06` |
| *(Support & API)* | `P0` | Theo §3.9 | `SCR-07`, `SCR-00` | `/gioi-thieu`, `/chinh-sach`, 404/error, `/api/v1/calendar/meta`, `/healthz` | `UX-F08` | `NFR-03`, `09`, `10`, `12`, `14` | `TC-003`, `017`, `018`, `019`, `020`, `023` | `S11`, `S12`, `S14`, `U10`, `W02`, `W13`–`W15`, `Q07`, `Q08` |
| `FR-08`–`FR-16` | `P1`–`P3` | Sau MVP | `SCR-08`–`SCR-11`, `TBD` | Chưa phát hành ở MVP | Ngoài MVP | Theo phase sau | Chưa test ở MVP | `X01`–`X11` |

---

### 4.2 Bảng 2 — Ma trận Độ phủ Màn hình (Đảm bảo không bỏ sót màn hình nào)

| Screen ID | Tên màn hình | Route chuẩn | Ưu tiên | FR / Yêu cầu phục vụ | UX Flows | Trạng thái bắt buộc (State Coverage) | Task Design | Task Code | Task QA |
|---|---|---|---|---|---|---|---|---|---|
| `SCR-00` | App Shell, Header, Mobile Menu, Footer, Shared Components | Bao bọc toàn site | `P0` | `FR-01`–`06`, `FR-12` | `UX-F01`–`F08` | `default`, `active-link`, `mobile-menu-open`, `focus-visible`, `loading`, `empty`, `error` | `U02`, `U03`, `U11`, `U12`, `U13` | `W01`–`W05` | `Q02`, `Q05`, `Q06` |
| `SCR-01` | Trang chủ "Hôm nay" | `/` | `P0` | `FR-01`, `FR-07` (`P0*`), `FR-12` | `UX-F01` | `ssr-valid-today`, `midnight-rollover`, `cultural-unavailable`, `no-holiday`, `server-error` | `U04`, `U11`–`U13` | `W06`, `W14` | `Q02`, `Q04`–`Q07` |
| `SCR-02` | Lịch ngày | `/lich-ngay/YYYY-MM-DD` | `P0` | `FR-02`, `FR-07` (`P0*`), `FR-12` | `UX-F02`, `UX-F08` | `valid`, `today`, `leap-lunar-month`, `boundary-disabled`, `cultural-unavailable`, `no-holiday`, `copy-success/fail`, `404/out-of-range` | `U05`, `U11`–`U13` | `W07`, `W14` | `Q02`, `Q04`–`Q08` |
| `SCR-03` | Lịch tháng | `/lich-thang/YYYY/MM` (`?day=DD`) | `P0` | `FR-03`, `FR-12` | `UX-F03`, `UX-F08` | `default`, `today-vs-selected`, `outside-month`, `holiday-marker`, `leap-month-label`, `disabled-out-of-range`, `noncanonical-redirect` | `U06`, `U11`–`U13` | `W08`, `W14` | `Q02`, `Q05`–`Q07` |
| `SCR-04` | Lịch năm | `/lich-nam/YYYY` | `P0` | `FR-04`, `FR-12` | `UX-F04`, `UX-F08` | `common-year`, `leap-year-29-feb`, `current-year-today-marker`, `boundary-disabled`, `404/out-of-range` | `U07`, `U11`–`U13` | `W09`, `W14` | `Q02`, `Q05`–`Q07` |
| `SCR-05` | Đổi ngày âm dương | `/doi-ngay-am-duong` | `P0` | `FR-05`, `FR-12` | `UX-F05`, `UX-F06`, `UX-F08` | `solar-to-lunar`, `lunar-to-solar`, `regular-vs-leap-month`, `submitting`, `valid-result`, `stale-cleared`, `field-error`, `api-error` | `U08`, `U11`–`U13` | `W10`, `W11`, `W14` | `Q03`, `Q05`, `Q06`, `Q08` |
| `SCR-06` | Ngày lễ & Sự kiện | `/ngay-le`, `/ngay-le/YYYY` | `P0` | `FR-06`, `FR-12` | `UX-F07` | `valid-grouped`, `filter-by-category`, `empty-filter`, `no-official-holiday-override`, `out-of-range` | `U09`, `U11`–`U13` | `W12`, `W14` | `Q03`, `Q05`–`Q07` |
| `SCR-07` | Giới thiệu, Nguồn, Chính sách & Lỗi | `/gioi-thieu`, `/chinh-sach`, `404`, `out-of-range`, `error` | `P0` | §3.9, `NFR-03`, `10`, `12` | `UX-F08` | `methodology-with-version`, `privacy-policy`, `404-invalid-date`, `out-of-range-recovery`, `500-safe-retry` | `U10`, `U11`–`U13` | `W02`, `W13`–`W15` | `Q02`, `Q05`–`Q08` |
| `SCR-08`–`SCR-11` & `TBD` | Xem ngày tốt, Đếm ngược, Văn khấn, Phong tục, Thời tiết, Nhắc lịch, Account/CMS, AI | Chưa gán ở MVP | `P1`–`P3` | `FR-08`–`FR-11`, `FR-13`–`FR-16` | Sau MVP | Không xuất hiện trong navigation MVP; giữ concept ở §12 nếu cần cho roadmap | Ngoài `U01`–`U13` | Ngoài `W01`–`W15` | `X01`–`X11` |

---

### 4.3 Bảng 3 — Ma trận Truy vết Non-Functional Requirements (`NFR-01`–`NFR-14`)

| NFR ID | Tên yêu cầu | Tiêu chí định lượng / kiểm chứng | FR / SCR chịu tác động | Test Case / Cách đo | Task phụ trách |
|---|---|---|---|---|---|
| `NFR-01` | Correctness | 100% verified fixtures độc lập pass; không có bug sai ngày mức blocker/high; không dùng `month=13` | `FR-01`–`FR-07`, `SCR-01`–`06` | Unit + Property + Golden Fixtures (`C03`–`C12`), `TC-001`–`012`, `Q01` | `S01`–`S05`, `C01`–`C12`, `Q01`, `Q03` |
| `NFR-02` | Performance | Mục tiêu Lighthouse Performance ≥ 95 trên production build theo profile chuẩn (chỉ công bố số đo thực) | `SCR-01`–`07` (đặc biệt `SCR-01`, `SCR-04`) | Lighthouse / lab benchmark trên production build | `S13`, `W09`, `W14`, `Q07` |
| `NFR-03` | SEO | Mục tiêu Lighthouse SEO ≥ 95; SSR HTML chứa nội dung chính không cần JS; canonical/sitemap/robots/404 đúng; staging `noindex` | `SCR-01`–`07` | `TC-017`, `018`, `019`, `023`, SEO audit | `S12`, `W14`, `Q02`, `Q07`, `R02` |
| `NFR-04` | Core Web Vitals | Mục tiêu `LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1` | `SCR-01`–`07` | Lab measurement sớm (`Q07`) & field data (`R06`) | `U03`, `W01`, `W14`, `Q07`, `R06` |
| `NFR-05` | Server / TTFB | Mục tiêu `TTFB <= 200ms` cho cache hit theo profile đo; home không cache qua nửa đêm VN | `SCR-01`–`07`, `/api/v1` | Đo TTFB warm/cold, `TC-021` | `S13`, `W14`, `Q04`, `Q07` |
| `NFR-06` | Accessibility | Hướng tới WCAG 2.2 AA: semantic HTML, contrast, keyboard-only flow, focus visible, touch target 44×44px, 200% zoom, `prefers-reduced-motion` | `FR-01`–`06`, `FR-12`, `SCR-00`–`07` | `TC-014`, `015`, `016`, `022` + automated scan & manual keyboard/SR | `U02`–`U11`, `W01`–`W13`, `Q06` |
| `NFR-07` | Responsive | Không tràn ngang toàn trang, không overlap/clipping tại `360`, `390`, `768`, `1024`, `1440` px; lịch tháng giữ đủ 7 cột | `SCR-00`–`SCR-07` | `TC-015`, `016`, screenshot review mọi breakpoint | `U03`–`U11`, `W01`–`W13`, `Q05` |
| `NFR-08` | Test Coverage | Mục tiêu Calendar Engine ≥ 95% line/branch, ưu tiên edge cases thực tế | `packages/calendar-engine` (`FR-01`–`07`) | Coverage report trong CI (`F02`, `C12`) | `F02`, `C01`–`C12`, `Q01` |
| `NFR-09` | Availability | Mục tiêu 99.9% khi ổn định; `/healthz`, graceful error handling khi DB/engine gặp sự cố | Hệ thống web + MySQL snapshot | Uptime monitoring sau release, `TC-020`, `TC-023` | `S14`, `W15`, `R02`, `R03`, `R06` |
| `NFR-10` | Security | Không secrets trong client/git; validate mọi route/input server-side; escape content; security headers/rate limit; không lộ stack trace/SQL | Tất cả routes, `/api/v1`, MySQL | `TC-003`, `010`, `020` + fuzzing/dependency audit | `S14`, `F02`, `W02`, `W15`, `Q08` |
| `NFR-11` | Maintainability | Engine pure TS độc lập React/Next.js/Prisma/clock hệ thống; TypeScript strict; kiến trúc modular monolith + ADR | Toàn bộ codebase | Lint/typecheck/import boundary check | `F01`, `F02`, `F04`, `S06`, `C01`–`C12` |
| `NFR-12` | Privacy | MVP không tài khoản, không thu PII ngoài mục đích cần thiết; không log dữ liệu nhạy cảm; minh bạch ở `/chinh-sach` | `SCR-07`, Analytics/Logging | Privacy & log review | `S14`, `U10`, `W13`, `W15`, `Q08` |
| `NFR-13` | Internationalization | Tiếng Việt đầy đủ dấu, nhất quán thuật ngữ (`Âm lịch`, `Dương lịch`, `Tháng nhuận`, `Hôm nay`), font hiển thị chuẩn; `Asia/Ho_Chi_Minh` | `SCR-00`–`SCR-07` | Visual & copy review + `TC-001` | `U02`, `U13`, `W01`, `Q05` |
| `NFR-14` | Compatibility | Hỗ trợ trình duyệt desktop & mobile phổ biến tương thích với phiên bản Next.js/React đã chốt | `SCR-00`–`SCR-07` | Ma trận trình duyệt xác nhận ở `Q05`/`R03` | `F01`, `Q05`, `R03` |

---

### 4.4 Bảng 4 — Ma trận Truy vết Kiểm thử (`TC-001`–`TC-023` & Nhóm Engine)

| Test ID / Nhóm | Mô tả ngắn | FR / NFR liên kết | SCR / Phạm vi | Task kiểm thử (`C` / `Q`) |
|---|---|---|---|---|
| `TC-001` | Mở `/` ở timezone VN và timezone thiết bị khác → cùng ngày VN | `FR-01`, `NFR-01`, `NFR-13` | `SCR-01` | `Q02`, `Q04` |
| `TC-002` | Deep link ngày hợp lệ khớp fixture (URL, title, HTML, âm/dương, văn hóa nếu verified) | `FR-02`, `FR-07`, `NFR-01`, `NFR-03` | `SCR-02` | `Q02` |
| `TC-003` | Path ngày sai hoặc vượt range → 404/validation rõ, không normalize | `FR-02`, `NFR-10` | `SCR-02`, `SCR-07` | `Q02`, `Q08` |
| `TC-004` | Next/Prev qua cuối tháng, cuối năm, năm nhuận | `FR-01`, `FR-02`, `NFR-01` | `SCR-01`, `SCR-02` | `Q02` |
| `TC-005` | Ngày đang chọn khác hôm nay trong lưới → 2 style tách biệt + panel đồng bộ | `FR-03`, `NFR-06` | `SCR-03` | `Q02`, `Q05` |
| `TC-006` | Tháng trước/sau, picker, ô tháng liền kề → grid/route/preview đồng bộ | `FR-03`, `NFR-01` | `SCR-03` | `Q02` |
| `TC-007` | Lịch năm nhuận/thường → đủ 12 tháng, `29/02` chỉ có ở năm nhuận | `FR-04`, `NFR-01` | `SCR-04` | `Q02` |
| `TC-008` | Đổi ngày Dương → Âm khớp fixture + link tới lịch ngày | `FR-05`, `NFR-01` | `SCR-05` | `Q03` |
| `TC-009` | Đổi ngày Âm → Dương cho tháng thường và tháng nhuận | `FR-05`, `NFR-01` | `SCR-05` | `Q03` |
| `TC-010` | Converter invalid day/leap/range → lỗi tại trường, xóa/cập nhật kết quả cũ | `FR-05`, `NFR-10` | `SCR-05` | `Q03`, `Q08` |
| `TC-011` | Danh sách ngày lễ âm/dương ở 2 năm khác nhau → khớp fixture, phân nhóm đúng | `FR-06`, `NFR-01` | `SCR-06` | `Q03` |
| `TC-012` | Culture data `unavailable` → lõi âm/dương hoạt động, không hiển thị giá trị giả | `FR-02`, `FR-07`, `NFR-01` | `SCR-01`, `SCR-02` | `Q01`, `Q03` |
| `TC-013` | Back/Forward/Reload → khôi phục URL và state đúng contract | `FR-01`–`FR-06`, `NFR-11` | `SCR-01`–`06` | `Q02` |
| `TC-014` | Keyboard-only flow toàn bộ màn hình & form | `FR-01`–`FR-06`, `NFR-06` | `SCR-00`–`07` | `Q06` |
| `TC-015` | Mobile `360px`/`390px` → lịch 7 cột đọc được, không overflow, menu dùng được | `FR-01`–`FR-06`, `NFR-07` | `SCR-00`–`07` | `Q05`, `Q06` |
| `TC-016` | Tablet/Desktop (`768`/`1024`/`1440px`) → cân đối, không overlap/clipping | `FR-01`–`FR-06`, `NFR-07` | `SCR-00`–`07` | `Q05`, `Q06` |
| `TC-017` | SSR HTML không JS → nội dung lịch chính và link điều hướng hoạt động | `FR-01`–`FR-06`, `NFR-03` | `SCR-01`–`07` | `Q02`, `Q07` |
| `TC-018` | Non-canonical valid route (vd: `/lich-thang/2026/2`) → redirect/normalize theo `S12` | `FR-03`, `FR-04`, `NFR-03` | `SCR-03`, `SCR-04` | `Q02`, `Q07` |
| `TC-019` | Sitemap/Metadata/Canonical/404 không index trang lỗi | `FR-01`–`06`, `NFR-03` | `SCR-01`–`07` | `Q07` |
| `TC-020` | Simulate engine/server error → fallback an toàn, log mã lỗi, không lộ stack | `NFR-09`, `NFR-10` | `SCR-01`–`07`, `/api/v1` | `Q08` |
| `TC-021` | Qua nửa đêm `00:00` VN với cache → `/` cập nhật hôm nay; `/lich-ngay/*` giữ nguyên | `FR-01`, `FR-02`, `NFR-05` | `SCR-01`, `SCR-02` | `Q04` |
| `TC-022` | Light Mode, 200% zoom, contrast WCAG AA, `prefers-reduced-motion` | `FR-12`, `NFR-06` | `SCR-00`–`07` | `Q06` |
| `TC-023` | Build/Deploy staging → smoke test, staging `noindex`, xác minh rollback | `NFR-03`, `NFR-09` | Staging & Infra | `R02`, `R03` |
| *Engine Unit / Property / Fixtures* | 13 nhóm §15.1 (`Gregorian`, `Weekday`, `Lunar conversion`, `Month leap`, `Boundary`, `Round-trip`, `Injected clock`, `Can Chi`, `Solar terms`, `Hours`, `Holidays`, `Grid`, `Provenance`) | `FR-01`–`FR-07`, `NFR-01`, `NFR-08`, `NFR-11` | `packages/calendar-engine` | `C01`–`C12`, `Q01` |

---

## 5. Danh sách Câu hỏi Mở (`TBD`) & Điểm Chờ Quyết định (`Proposed`)

Không có nội dung nào dưới đây được tự ý mặc định `Accepted`. Mọi điểm mở được chuyển tới `A04` và các task tương ứng của Phase `S`/`U`/`R` để Chủ dự án hoặc Reviewer xem xét:

| ID | Nội dung câu hỏi / Điểm mở | Trạng thái | Tác động tới | Chủ sở hữu quyết định | Mốc giải quyết |
|---|---|---|---|---|---|
| `TBD-01` | Tên chính thức là `Lịch Việt`, nhưng **domain, logo và nhận diện đồ họa** chốt thế nào? | `TBD` | `SCR-00`, `SCR-07`, `SEO` | Chủ dự án | `A04` / `U02` / `R01` |
| `TBD-02` | **Nguồn thuật toán âm lịch Việt Nam, license & bộ fixture độc lập** nào được chọn? Phạm vi năm thực tế công bố là toàn bộ `1900–2100` hay thu hẹp theo dữ liệu kiểm chứng? | `TBD` | `FR-01`–`FR-06`, `NFR-01` | System Designer + Chủ dự án | `S01`, `S02`, `G02` |
| `TBD-03` | **Gate `FR-07`:** Nguồn, quy ước Can Chi năm/tháng/ngày (Tết vs Lập Xuân; tháng âm vs tháng tiết khí), mô hình thời điểm tiết khí, và quy tắc 12 giờ hoàng đạo/hắc đạo (giờ Tý qua nửa đêm) có đủ để phát hành ở MVP hay tạm ẩn một phần? | `TBD` | `FR-07`, `SCR-01`, `SCR-02` | System Designer + Chủ dự án | `A04`, `S04`, `G02` |
| `TBD-04` | Trong `SCR-03` (Lịch tháng), khi chuyển sang tháng khác bằng nút `‹`/`›`, ngày đang chọn trên panel đặt về **ngày 1** (đề xuất của `MASTER_DESIGN.md`) hay giữ `day-of-month` (kẹp cuối tháng)? | `Proposed` | `FR-03`, `SCR-03`, `TC-006` | UI/UX Designer + Chủ dự án | `U06`, `S12` |
| `TBD-05` | Trang `/ngay-le` (không có `/YYYY`) chọn canonical là chính `/ngay-le` hay trỏ canonical động về `/ngay-le/{currentYear}`? | `TBD` | `FR-06`, `SCR-06`, `NFR-03` | System Designer | `S12` |
| `TBD-06` | Chính sách **SEO index có chọn lọc**: index trước tháng/năm hiện tại và các năm gần, hay mở rộng tới đâu trong phạm vi hỗ trợ? Có tạo sitemap phân mảnh theo thập kỷ/năm không? | `Proposed` | `NFR-03`, `TC-019` | Chủ dự án + System Designer | `A04`, `S12` |
| `TBD-07` | **Nguồn ngày lễ chính thức & lịch nghỉ hằng năm** (`RuleSource`) sử dụng nguồn công bố nào; quy trình cập nhật override khi Nhà nước công bố lịch nghỉ Tết/lễ? | `TBD` | `FR-06`, `SCR-06` | System Designer + Chủ dự án | `S05`, `R06` |
| `TBD-08` | **Cơ chế cập nhật qua nửa đêm `00:00` VN trên `/`:** dùng dynamic SSR + `Cache-Control` tính TTL tới nửa đêm VN, client visibility/focus check, hay timer nhẹ? | `Proposed` | `FR-01`, `NFR-05`, `TC-021` | System Designer | `S13` |
| `TBD-09` | **Kênh liên hệ / báo lỗi dữ liệu** ở `SCR-07` và Footer dùng email/form hay link trang ngoài; mức tối thiểu cho chính sách quyền riêng tư? | `TBD` | `SCR-00`, `SCR-07`, `NFR-12` | Chủ dự án | `A04`, `U10` |
| `TBD-10` | Danh sách thư viện hỗ trợ (`Prisma`, `Tailwind CSS`, `shadcn/ui`, `Zod`, `Vitest`, `Playwright`, `pnpm`) và hạ tầng hosting/budget (`VPS + Docker + Nginx` hay managed hosting)? | `Proposed` | Hạ tầng & Tech Stack | System Designer + Chủ dự án | `S06`, `S08`, `G02`, `R01` |

---

## 6. Checklist Tự kiểm tra Ma trận (Developer Self-Check trước khi gửi `IN_REVIEW`)

- [x] Toàn bộ `FR-01`–`FR-07` và `FR-12` (Light Mode) đều có Input, Output, States, Edge Cases, Data Classification và AC đánh số kiểm thử được.
- [x] `FR-07` có Gate nguồn dữ liệu tách biệt 4 điều kiện mở khóa và cơ chế fallback `unavailable` rõ ràng; đã phản ánh việc chuyển *"việc nên làm / kiêng kỵ"* và *Dark Mode* sang `P1` theo Quyết định `A01`.
- [x] Đầy đủ màn hình `SCR-00`–`SCR-07` (MVP) và `SCR-08`–`SCR-11`/`TBD` (Post-MVP), bao gồm trang giới thiệu/nguồn/chính sách/lỗi và `/api/v1/calendar/*`.
- [x] Bao phủ trọn vẹn `NFR-01`–`NFR-14`, `UX-F01`–`UX-F08`, `TC-001`–`TC-023` và 13 nhóm test Engine §15.1.
- [x] Không viết source code production, không tạo DB thật, không bịa dữ liệu lịch hay dùng `month = 13`.
