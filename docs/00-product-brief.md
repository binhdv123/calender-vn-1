# Product Brief & MVP Scope — Lịch Việt

- **Task ID:** A01
- **Trạng thái:** `IN_REVIEW` (chờ chủ dự án duyệt phạm vi P0)
- **Ngày lập:** 2026-12-17
- **Tài liệu gốc:** [MASTER_DESIGN.md](./MASTER_DESIGN.md) (Phiên bản 1.0, Phần A & Mục 18–19)

---

## 1. Tổng quan & Mục tiêu Sản phẩm

- **Tên tạm thời:** Lịch Việt (*Proposed* — chờ chốt tên chính thức, domain và nhận diện).
- **Bản chất sản phẩm:** Website tra cứu **Lịch Vạn Niên Việt Nam**, tập trung vào hai nhóm dữ liệu tách biệt:
  1. **Dữ liệu lịch có thể kiểm chứng:** ngày dương (Gregorian), ngày âm (lịch Việt Nam), tháng nhuận (`isLeapMonth`), thứ, Can Chi theo quy ước đã chọn, tiết khí, ngày lễ và mốc thời gian theo múi giờ chuẩn `Asia/Ho_Chi_Minh` (UTC+7).
  2. **Nội dung văn hóa tham khảo:** giờ hoàng đạo/hắc đạo, việc nên làm/kiêng kỵ, phong tục — luôn tách biệt khỏi dữ liệu lịch lõi, ghi rõ nguồn/quy ước và không trình bày như kết luận khoa học.
- **Nền tảng:** **Web-first responsive** (desktop, tablet, mobile browser). Không phát triển native mobile app (Android/iOS) trong MVP.
- **Mục tiêu chính:**
  - Người dùng biết ngay hôm nay là ngày gì (dương/âm), thứ, Can Chi đã xác minh và sự kiện liên quan ngay khi mở trang mà không cần đăng nhập.
  - Tra cứu ngày/tháng/năm bất kỳ và đổi ngày âm – dương hai chiều chính xác (bao gồm tháng nhuận và giao năm) trong phạm vi hỗ trợ.
  - Nhất quán dữ liệu lịch giữa các màn hình, thiết bị và múi giờ hệ thống.
  - URL rõ ràng, chia sẻ được, hỗ trợ SEO trung thực (SSR/HTML có nội dung lõi, không tạo trang SEO rỗng).
  - Tách riêng `Calendar Engine` độc lập framework để tái sử dụng về sau.

---

## 2. Nhóm Người dùng Mục tiêu (Personas)

| Persona | Nhu cầu chính | Ưu tiên UX |
|---|---|---|
| Người tra cứu hằng ngày | Xem hôm nay, ngày âm, rằm/mùng một | Hiển thị ngay ở màn hình đầu, chữ lớn, ít thao tác |
| Người lên kế hoạch gia đình | Xem ngày lễ, ngày giỗ, lịch tháng | Điều hướng nhanh, đổi ngày/tháng rõ ràng |
| Người quan tâm văn hóa | Can Chi, tiết khí, giờ tốt, phong tục | Giải thích dễ hiểu, ghi rõ nguồn và nhãn tham khảo |
| Người tìm từ Google | Tra cứu một ngày hoặc tháng cụ thể | Vào đúng deep link, SSR đầy đủ, không cần đăng nhập |
| Người dùng lớn tuổi | Chữ đọc dễ, nút rõ, thao tác đơn giản | Tương phản cao, không phụ thuộc thao tác vuốt/gesture |

---

## 3. Phạm vi Sản phẩm (In-Scope vs Out-of-Scope)

### 3.1 Bảng In-Scope / Out-of-Scope MVP

| Hạng mục | Trạng thái | Ghi chú |
|---|---|---|
| Website responsive (`360px`–`1440px+`) | **In-Scope (P0)** | Desktop-first nhưng mobile browser là trải nghiệm hoàn chỉnh |
| Trang chủ *Hôm nay* (`/`) theo giờ `Asia/Ho_Chi_Minh` | **In-Scope (P0)** | `FR-01` / `SCR-01` |
| Lịch ngày (`/lich-ngay/YYYY-MM-DD`) | **In-Scope (P0)** | `FR-02` / `SCR-02` |
| Lịch tháng (`/lich-thang/YYYY/MM`) | **In-Scope (P0)** | `FR-03` / `SCR-03` |
| Lịch năm (`/lich-nam/YYYY`) | **In-Scope (P0)** | `FR-04` / `SCR-04` |
| Đổi ngày âm – dương hai chiều (`/doi-ngay-am-duong`) | **In-Scope (P0)** | `FR-05` / `SCR-05` |
| Danh sách ngày lễ & sự kiện theo năm (`/ngay-le`, `/ngay-le/YYYY`) | **In-Scope (P0)** | `FR-06` / `SCR-06` |
| Giới thiệu phương pháp, nguồn, chính sách, trang lỗi (404/out-of-range) | **In-Scope (P0)** | `SCR-07` |
| Can Chi, tiết khí, giờ hoàng đạo/hắc đạo | **In-Scope có điều kiện (`P0*`)** | `FR-07` — chỉ hiển thị phần có quy tắc, nguồn & fixture đã duyệt; nếu thiếu phải ẩn riêng phần chưa xác minh |
| Light Mode hoàn chỉnh | **In-Scope (P0)** | `FR-12` (phần Light Mode) |
| Xem ngày tốt theo mục đích, Đếm ngược, Văn khấn, Phong tục | **Out-of-Scope MVP (`P1`)** | Chỉ làm sau khi xong lõi MVP và có nguồn nội dung hợp pháp |
| Dark Mode & tùy chọn cỡ chữ | **Out-of-Scope MVP (`P1`)** | Có thể chuẩn bị design token từ đầu, chưa bật UI trong MVP |
| Thời tiết, Nhắc lịch âm, Tài khoản/Đăng nhập/CMS | **Out-of-Scope MVP (`P2`)** | Không xây dựng backend riêng, PostgreSQL, Redis ở MVP (trừ khi ADR DB thay đổi) |
| AI Chatbot, Native Mobile App (Android/iOS), Public API, Quảng cáo | **Out-of-Scope MVP (`P3` / Ngoài phạm vi)** | Không đưa vào MVP; không tạo menu/link rỗng trỏ tới tính năng chưa có |
| Quản lý công việc, đặt lịch họp (meeting), habit tracker, todo | **Out-of-Scope (Tuyệt đối)** | Trái bản chất sản phẩm Lịch Vạn Niên |

---

## 4. Ma trận Chức năng & Tiêu chí Nghiệm thu (`FR-01` – `FR-16`)

| FR | Module | Ưu tiên | Màn hình | Tóm tắt yêu cầu | AC liên kết & Điều kiện |
|---|---|---|---|---|---|
| `FR-01` | Trang chủ | `P0` | `SCR-01` (`/`) | Hiển thị hôm nay theo `Asia/Ho_Chi_Minh`, dương/âm, tháng nhuận, Can Chi xác minh, sự kiện, điều hướng nhanh, lưới tháng rút gọn trên desktop | `AC-01`: Không cần login; đúng giờ VN qua nửa đêm; chọn ngày khác chuyển tới route ngày cụ thể |
| `FR-02` | Lịch ngày | `P0` | `SCR-02` (`/lich-ngay/YYYY-MM-DD`) | Ngày trước/sau, hôm nay, chọn ngày, khối dương/âm, chi tiết ngày, văn hóa tham khảo có nguồn, copy link | `AC-02`: Xử lý đúng đầu/cuối tháng, năm nhuận, tháng nhuận; disable nút vượt range; URL sai trả 404/validation (không tự sửa ngày) |
| `FR-03` | Lịch tháng | `P0` | `SCR-03` (`/lich-thang/YYYY/MM`) | Lưới 7 cột (T2–CN đề xuất), dương chính/âm phụ, ngày 1 âm ghi tháng + chỉ báo nhuận, phân biệt hôm nay/đang chọn/lễ, panel chi tiết | `AC-03`: Đúng số ngày 28–31 và offset; điều hướng bàn phím đầy đủ; không chỉ dựa vào màu đỏ/xanh |
| `FR-04` | Lịch năm | `P0` | `SCR-04` (`/lich-nam/YYYY`) | Tổng quan 12 tháng, nổi bật hôm nay & lễ chính, chọn tháng/năm, về năm hiện tại | `AC-04`: Đủ 12 tháng không trùng; năm nhuận có 29/2; mobile không tràn ngang |
| `FR-05` | Đổi ngày | `P0` | `SCR-05` (`/doi-ngay-am-duong`) | Đổi Dương → Âm và Âm → Dương (chọn rõ tháng thường / tháng nhuận), link tới lịch ngày | `AC-05`: Round-trip khớp fixture; không tự normalize `31/02`; báo lỗi ngày 30 ở tháng thiếu hoặc tháng nhuận không tồn tại; xóa/cập nhật kết quả cũ tránh hiểu nhầm |
| `FR-06` | Ngày lễ | `P0` | `SCR-06` (`/ngay-le`, `/ngay-le/YYYY`) | Danh sách theo năm, phân nhóm (ngày lễ, kỷ niệm, truyền thống), ngày âm quy đổi qua cùng engine | `AC-06`: Không đánh đồng ngày kỷ niệm/truyền thống là ngày nghỉ chính thức; không suy đoán lịch nghỉ bù nếu thiếu nguồn |
| `FR-07` | Văn hóa ngày | `P0*` | `SCR-01`, `SCR-02` | Can Chi năm/tháng/ngày, tiết khí, 12 giờ hoàng đạo/hắc đạo (rõ quy ước giờ Tý qua nửa đêm) | `AC-07`: Phải có quy tắc xác định, nguồn, fixture và disclaimer; nếu thiếu nguồn phải ẩn riêng phần chưa xác minh, không bịa giá trị giả |
| `FR-08` | Xem ngày tốt | `P1` | `SCR-08` | Lọc ngày theo mục đích (cưới hỏi, khai trương...) | Backlog sau MVP; minh bạch quy tắc, không cam kết kết quả |
| `FR-09` | Đếm ngược | `P1` | `SCR-09` | Đếm ngược Tết Nguyên đán & sự kiện | Backlog sau MVP; tính theo giờ VN |
| `FR-10` | Văn khấn | `P1` | `SCR-10` | Danh mục & bài văn khấn | Backlog sau MVP; chỉ dùng văn bản có quyền/tự biên soạn |
| `FR-11` | Phong tục | `P1/P2` | `SCR-11` | Giải thích văn hóa, con giáp, ngũ hành | Backlog sau MVP; ghi rõ quan niệm & nguồn |
| `FR-12` | Cài đặt trình bày | `P0` (Sáng) / `P1` (Tối, cỡ chữ) | Chung | Light Mode ở MVP; Dark Mode & cỡ chữ ở P1 | MVP chỉ bắt buộc Light Mode |
| `FR-13` | Thời tiết | `P2` | `TBD` | Thời tiết theo địa phương (cần đồng ý quyền) | Backlog P2 |
| `FR-14` | Nhắc lịch | `P2` | `TBD` | Nhắc ngày giỗ âm, sinh nhật, sự kiện | Backlog P2 (đòi hỏi backend/DB/thông báo) |
| `FR-15` | User/Admin | `P2` | `TBD` | Tài khoản, CMS quản trị nội dung | Backlog P2 |
| `FR-16` | AI | `P3` | `TBD` | Hỏi đáp lịch & văn hóa có provenance | Backlog P3; không thay thế Calendar Engine |

---

## 5. Giả định Đề xuất (Proposed Assumptions — Chưa phải quyết định cuối)

Các mục dưới đây đang ở trạng thái **Proposed** theo `docs/MASTER_DESIGN.md` và cần kiểm chứng/phê duyệt ở các task tiếp theo (`A04`, `S01`–`S15`, `U01`–`U13`):

1. **Stack đề xuất (`Proposed`):** Next.js App Router + TypeScript strict + Tailwind CSS + pnpm workspace (`apps/web` và `packages/calendar-engine`), không dùng backend/DB riêng ở MVP (`ADR-003`, `ADR-004`, `ADR-DB-001`).
2. **Phạm vi năm đề xuất (`TBD`):** Mục tiêu ban đầu `1900`–`2100` dương lịch; phạm vi phát hành thực tế sẽ chốt sau khi đối chiếu thuật toán/nguồn lịch ở `S01`–`S02` (`ADR-006`).
3. **Quy ước tuần & giao diện (`Proposed`):** Tuần bắt đầu từ Thứ Hai (`ADR-011`); bảng màu Light Mode lấy cảm hứng đỏ son (`#A52B33`), nền kem (`#F8F5EF`), vàng đồng (`#A77C3A`) và font tiếng Việt (`Be Vietnam Pro`) (`ADR-009`).
4. **Chính sách `FR-07` (`TBD`):** Nếu đến mốc Design Gate chưa đủ nguồn/fixture xác minh cho một phần của `FR-07` (vd: giờ hoàng đạo hoặc tiết khí chi tiết), phần đó sẽ ở trạng thái `unavailable` theo `AC-07` và chờ chủ dự án duyệt điều chỉnh phạm vi (`ADR-016`).

---

## 6. Câu hỏi Mở Cần Chủ Dự Án Chốt (từ Mục 19 `MASTER_DESIGN.md`)

1. Tên chính thức, domain, logo/nhận diện và nhóm người dùng ưu tiên nhất?
2. Phạm vi năm cần hỗ trợ (chỉ hiện đại hay cả lịch sử)?
3. Nguồn/thuật toán âm lịch Việt Nam nào được phép sử dụng (license) và dùng làm chuẩn đối chiếu độc lập?
4. Quy ước Can Chi (tính năm theo Tết âm hay Lập Xuân, tháng theo tháng âm hay tiết khí), tiết khí, giờ hoàng đạo nào được chọn cho `P0*`?
5. Có cần nội dung "việc nên làm/kiêng kỵ" ngay bản phát hành đầu hay trì hoãn sang `P1`?
6. Dark Mode giữ ở `P1` hay cần ngay ở MVP?
7. Có đồng ý tuần bắt đầu Thứ Hai, palette đỏ son/kem và cấu trúc header như đề xuất không?
8. Phạm vi index SEO: ưu tiên năm hiện tại/các tháng gần hay mở rộng?
9. Nền tảng hosting, domain, ngân sách và CI dự kiến?
10. Kênh tiếp nhận phản hồi và quy trình cập nhật lịch nghỉ chính thức hằng năm?
