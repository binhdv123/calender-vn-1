# System Design — Kiến trúc Tổng thể Lịch Việt

- **Task ID:** `S06`
- **Ngày lập:** `2026-12-17`
- **Trạng thái:** **`Proposed` (Chờ Reviewer Agent kiểm tra độc lập; các quyết định kiến trúc chờ Chủ dự án phê duyệt tại `S08`, `S15` và Design Gate `G02`)**
- **Phạm vi Phase:** Design Phase trước `G02` — tài liệu đặc tả kiến trúc tổng thể, ranh giới module, sơ đồ ngữ cảnh/thành phần/triển khai, trade-offs và đề xuất tech stack; **không** scaffold source code hay tạo database thật trước `G02`.
- **Tài liệu tham chiếu bắt buộc:**
  - [MASTER_DESIGN.md](./MASTER_DESIGN.md) (v1.2 — Next.js Full-stack + TypeScript + MySQL, Phần B §4–§7, §18–§20)
  - [00-product-brief.md](./00-product-brief.md) (`A01` — `DONE`)
  - [traceability.md](./requirements/traceability.md) (`A03` — `DONE`)
  - [ADR-001-002-016.md](./adr/ADR-001-002-016.md) & [decision-log.md](./project/decision-log.md) (`A04` — `DONE`)
  - [lunar-calendar-sources.md](./research/lunar-calendar-sources.md) (`S01` — `DONE`)
  - [03-calendar-rules.md](./03-calendar-rules.md) & [ADR-005-006-007.md](./adr/ADR-005-006-007.md) (`S02` — `DONE`)
  - [calendar-engine.md](./design/calendar-engine.md) & [fixture-manifest.md](./research/fixture-manifest.md) (`S03` — `DONE`)
  - [cultural-rules.md](./design/cultural-rules.md) & [ADR-008.md](./adr/ADR-008.md) (`S04` — `DONE`)
  - [holiday-rules.md](./design/holiday-rules.md) & [ADR-014.md](./adr/ADR-014.md) (`S05` — `DONE`)
  - [ADR-003-004.md](./adr/ADR-003-004.md) *(đồng đầu ra của `S06`)*

---

## 1. Mục tiêu, Phạm vi & Nguyên tắc Kiến trúc

### 1.1 Mục tiêu Kiến trúc
Thiết kế một hệ thống web **Lịch Vạn Niên Việt Nam** (`Lịch Việt`) có độ tin cậy dữ liệu cao, tốc độ phản hồi nhanh, hỗ trợ SEO trung thực và dễ bảo trì lâu dài, đáp ứng đồng thời:
1. **Single Source of Calendar Truth:** Toàn bộ phép tính ngày dương, âm lịch Việt Nam (`UTC+7`, `isLeapMonth: boolean`), ngày lễ và các phần `FR-07` đã qua kiểm chứng (`canChi`, `solarTerm`, `auspiciousHours`) đi qua một **Pure TypeScript Calendar Engine** duy nhất (`packages/calendar-engine`).
2. **Nhất quán giữa SSR và Client/API:** Người dùng truy cập qua trình duyệt, search crawler hoặc tương tác API (`/api/v1/calendar/*`) luôn nhận cùng một kết quả theo cùng `rulesVersion` và múi giờ chuẩn `Asia/Ho_Chi_Minh`.
3. **Web-first Responsive, Tối giản Hạ tầng:** Một ứng dụng Next.js Full-stack Modular Monolith vận hành theo mô hình **Docker-first Development** (`app` + `mysql` nội bộ), không phát sinh dịch vụ thừa ngoài phạm vi MVP đã chốt.

### 1.2 Tóm tắt Phạm vi & Ràng buộc từ `A01`–`S05`
| Phân loại | Phạm vi | Ràng buộc kiến trúc chính |
|---|---|---|
| **`P0` (MVP Bắt buộc)** | `FR-01`–`FR-06`, `FR-12` (Light Mode), `SCR-00`–`SCR-07`, `/api/v1/calendar/*` (same-origin), `/healthz` | Tuần bắt đầu Thứ Hai; Gregorian civil date; `isLeapMonth: boolean` (cấm `month = 13`); phạm vi năm đề xuất `1901–2100` *(chỉ công bố dải pass 100% fixture tại `C03`–`Q01`)* |
| **`P0*` (Có điều kiện)** | `FR-07`: Can Chi, Tiết khí, 12 Giờ Hoàng đạo/Hắc đạo (`ADR-016` Phương án A `Accepted`) | Tách `DATA-CULT` khỏi `DATA-CORE`; mặc định trả `CulturalInfo.status = "unavailable"` nếu thiếu nguồn/fixture/duyệt; bắt buộc kèm `sourceIds` + disclaimer |
| **`P1`–`P3` (Ngoài MVP)** | Việc nên làm/kiêng kỵ, Dark Mode/cỡ chữ, Xem ngày tốt, Đếm ngược, Văn khấn, Phong tục, Thời tiết, Nhắc lịch, Account/CMS, Public API bên thứ ba, Native Mobile, AI | **Không** tạo menu/link rỗng hoặc bảng DB/endpoint kích hoạt trước khi được duyệt mở phase mới (`X01`–`X11`); loại trừ tuyệt đối todo/meeting/habit tracker |
| **Hạ tầng đã chốt (`A01`, `A04`)** | **Next.js Full-stack + TypeScript strict + MySQL**, **Docker-first**, định hướng VPS + Docker + Nginx | **Không** dùng Laravel; **không** mặc định thêm Redis, Queue, Microservices; chi tiết vận hành MySQL vs file snapshot chờ chốt tại `S08` |

---

## 2. Phân tích Lựa chọn Kiến trúc & Trade-offs

### 2.1 So sánh 3 Mô hình Kiến trúc Hệ thống (`ADR-003`)

| Tiêu chí | Phương án 1 *(Đề xuất)*: **Next.js Full-stack Modular Monolith** | Phương án 2 *(Đã loại ở v1.2)*: **Next.js FE + Backend API riêng (Laravel/NestJS)** | Phương án 3: **Pure SSG 100% (Static HTML toàn bộ năm)** |
|---|---|---|---|
| **Độ nhất quán thuật toán lịch** | **Cao nhất** — 1 Engine TS duy nhất cho cả SSR, Route Handlers và tests | Trung bình/Thấp nếu khác ngôn ngữ (PHP vs TS) | Cao nếu build từ 1 Engine, nhưng bất tiện với converter động |
| **Hiệu năng SSR & Độ trễ** | **Tốt** — Server Component gọi trực tiếp `CalendarService`, 0 network hop nội bộ | Tốn thêm 1 hop HTTP nội bộ mỗi lần render SSR | Rất tốt khi hit CDN, nhưng không xử lý được logic động |
| **Trang chủ `/` qua nửa đêm VN** | **Đáp ứng tự nhiên** (`AC-01.3`) qua dynamic SSR / TTL đến `23:59:59 UTC+7` | Đáp ứng được nhưng tốn 2 tầng cache | **Kém** — phải rebuild/invalidate toàn bộ static home mỗi ngày đúng `00:00 UTC+7` |
| **Converter & Validation (`FR-05`)** | Tốt — Same-origin `GET /api/v1/calendar/convert/*` dùng chung server validation | Tốt | Phải đẩy toàn bộ engine + dữ liệu rule xuống trình duyệt hoặc vẫn cần server API |
| **SEO có chọn lọc (`ADR-012`)** | Tạo HTML on-demand cho trang giá trị, dễ kiểm soát sitemap & 404/out-of-range | Tốt | Dễ phình build thành ~73.000+ trang mỏng trong CI/CD |
| **Độ phức tạp vận hành & chi phí** | **Thấp** — 1 container `app` + 1 container `mysql` nội bộ trên VPS | Cao — phải triển khai, monitor, bảo mật 2 ứng dụng riêng | Thấp nhất nhưng không đủ đáp ứng toàn bộ FR MVP |

### 2.2 So sánh Chiến lược Render theo Nhóm Route (Tổng quan cho `S12` & `S13`)

| Nhóm màn hình | Route chuẩn | Chiến lược đề xuất | Lý do kỹ thuật & Đánh đổi |
|---|---|---|---|
| `SCR-01` Trang chủ | `/` | **Dynamic SSR** *(hoặc server cache có TTL không vượt quá `00:00:00 UTC+7`)* | Bảo đảm `AC-01.1`/`AC-01.3` (`TC-001`, `TC-021`): không bao giờ trả ngày hôm qua sau nửa đêm Việt Nam, không phụ thuộc timezone thiết bị. |
| `SCR-02` Lịch ngày | `/lich-ngay/YYYY-MM-DD` | **On-demand SSR + Cache/ISR theo `(date, rulesVersion)`** | Dữ liệu ngày cố định là deterministic theo `rulesVersion`; tránh pre-render 73.049 ngày lúc build (`NFR-02`, `S13`). |
| `SCR-03` Lịch tháng | `/lich-thang/YYYY/MM` (`?day=DD`) | **On-demand SSR + Cache theo `(year, month, rulesVersion)`** *(query `?day` đọc an toàn ở server/client)* | Giữ SSR HTML đầy đủ cho lưới tháng 7 cột (`TC-017`), canonical bỏ `?day` (`S12`). |
| `SCR-04` Lịch năm | `/lich-nam/YYYY` | **On-demand SSR + Cache theo `(year, rulesVersion)`** | Tính `YearOverview` gọn (zero N+1), cache hit đạt `TTFB <= 200ms` (`NFR-05`). |
| `SCR-05` Đổi ngày | `/doi-ngay-am-duong` | **Static/SSR Shell + Same-origin `/api/v1/calendar/convert/*` & `lunar-months/{year}`** | Không nhồi toàn bộ engine/rule xuống bundle trình duyệt; mọi validation dùng chung 1 nguồn server (`AC-05`). |
| `SCR-06` Ngày lễ | `/ngay-le`, `/ngay-le/YYYY` | `/ngay-le`: **Dynamic theo năm VN hiện tại**; `/ngay-le/YYYY`: **On-demand SSR + Cache theo `(year, rulesVersion)`** | Dễ cập nhật tức thì khi có `HolidayOverride` mới và invalidate theo `rulesVersion` (`S05`, `S13`). |
| `SCR-07` Hỗ trợ & Lỗi | `/gioi-thieu`, `/chinh-sach`, `404` | **Static / Pre-rendered** (gắn `rulesVersion` & manifest khi build/publish); trang lỗi `noindex` | Tải tức thì, không tốn tài nguyên server cho trang tĩnh. |

### 2.3 Chính sách Tối giản Hạ tầng (Không Mặc định Thêm Thành phần Thừa)
Theo yêu cầu kiểm soát phạm vi `A01`, `A04` và AC của `S06`:
1. **Không Laravel / Backend tách rời:** Loại bỏ hoàn toàn theo `MASTER_DESIGN.md` v1.2.
2. **Không Redis / Memcached ở MVP:** Next.js in-memory/filesystem cache theo `rulesVersion` + HTTP `Cache-Control` qua Nginx đủ đáp ứng cho giai đoạn MVP; chỉ xem xét Redis khi có benchmark chứng minh nghẽn thực tế (`MASTER_DESIGN.md` §4.2).
3. **Không Message Queue / Worker Daemon riêng:** MVP là ứng dụng tra cứu read-only, không có email nhắc lịch (`FR-14` thuộc `P2`) hay job nền bất đồng bộ.
4. **Không tự ý áp đặt DB lưu mọi ngày hoặc Auth/CMS:** Dù `MySQL` đã được định hướng cho *reference data & versioning* (`ADR-DB-001`), tầng ứng dụng chỉ giao tiếp qua interface **`RuleRepository`** và tuyệt đối **không** tạo bảng lưu sẵn 73.000+ ngày âm/dương; quyết định cuối cùng về sử dụng MySQL runtime hay versioned file snapshot cho MVP sẽ do Chủ dự án chốt tại Gate **`S08`**.

---

## 3. Sơ đồ Kiến trúc Hệ thống

### 3.1 System Context Diagram (Ngữ cảnh Hệ thống)

```mermaid
flowchart LR
  USER["Người dùng Web\n(Desktop 1024–1440px, Tablet 768px, Mobile 360–390px)"]
  CRAWLER["Search Crawlers\n(Googlebot, Bingbot...)"]
  SYS["Hệ thống Lịch Việt\n(Next.js Full-stack + Calendar Engine + Reference Snapshot)"]
  OFFLINE["Nguồn Đối chiếu Offline & Pháp lý\n(NASA UT, HKO Open Data, Lê Thành Lân, chinhphu.vn)\nChỉ dùng khi biên tập/kiểm chứng C03 & F03"]
  MOBILE["Native Mobile App (P3 / X10)\nNgoài phạm vi MVP"]

  USER -- "HTTPS (Pages SSR & Same-origin /api/v1)" --> SYS
  CRAWLER -- "HTTPS (SSR HTML, sitemap.xml, robots.txt)" --> SYS
  OFFLINE -. "Import/Audit offline có version (Không gọi runtime)" .-> SYS
  MOBILE -. "HTTPS JSON /api/v1 (Tương lai P3)" .-> SYS
```

**Điểm kiến trúc quan trọng:** Ở runtime production, Hệ thống Lịch Việt **không phụ thuộc bất kỳ API thời tiết, lịch hay thiên văn bên thứ ba nào qua Internet**. Điều này loại bỏ hoàn toàn điểm lỗi mạng ngoại vi, bảo đảm `NFR-09` (Availability) và giữ thời gian phản hồi ổn định (`NFR-05`).

### 3.2 Container & Component Diagram (Cấu trúc Nội bộ & Luồng Phụ thuộc)

```mermaid
flowchart TD
  subgraph Client["Browser / Search Crawler"]
    UI_CLIENT["Client Interactive Islands\n(DatePicker, MonthPanel, ConverterForm SCR-05, HolidayFilter)"]
  end

  subgraph Edge["Edge / Gateway (Production VPS)"]
    NGINX["Nginx Reverse Proxy\n(TLS 1.2/1.3, Security Headers, Basic Rate Limit)"]
  end

  subgraph WebApp["Container: app (Next.js App Router / Node.js Runtime)"]
    PAGES["App Router Pages & Server Components\n(/, /lich-ngay/*, /lich-thang/*, /lich-nam/*, /ngay-le/*, /gioi-thieu, /chinh-sach)"]
    API["Next.js Route Handlers\n(/api/v1/calendar/*, /healthz)\nZod Input Validation & HTTP Error Mapping"]
    APP_SVC["Server Application Services (apps/web/src/server/calendar/)\n- CalendarService (Day/Month/Year/Convert/Holiday)\n- ClockAdapter (Asia/Ho_Chi_Minh -> SolarDate)\n- RuleSnapshotResolver"]
    REPO_PORT["RuleRepository Port (Interface)"]
    ENGINE["packages/calendar-engine (Pure TypeScript)\ndomain | solar | astronomy | lunar | holidays\ncan-chi | solar-terms | culture | day | month | year"]
    REPO_ADAPTER["RuleRepository Adapter\n(Versioned JSON/TS Seed hoặc Prisma/MySQL — chốt tại S08)"]
  end

  subgraph DataLayer["Reference Storage (Chốt chi tiết tại S08–S10)"]
    SEED["Versioned Reviewed Data\n(data/calendar/ + manifest + checksum)"]
    MYSQL[("Container: mysql (Private Port 3306)\nPublished RuleSnapshot & Provenance")]
  end

  UI_CLIENT -- "Same-origin HTTPS JSON (/api/v1)" --> NGINX
  NGINX --> PAGES
  NGINX --> API
  UI_CLIENT -. "SSR HTML Navigation" .-> PAGES

  PAGES -- "Gọi trực tiếp (0 HTTP loopback)" --> APP_SVC
  API -- "Dùng chung Service" --> APP_SVC

  APP_SVC --> ENGINE
  APP_SVC --> REPO_PORT
  REPO_ADAPTER -. implements .-> REPO_PORT
  REPO_ADAPTER --> MYSQL
  REPO_ADAPTER -. "Fallback / Seed Import" .-> SEED
  SEED -. "Validate & Atomic Publish CLI" .-> MYSQL
```

### 3.3 Deployment Context Diagram (Docker-first Local & Production VPS Đề xuất)

```mermaid
flowchart TB
  subgraph Host["Host / CI / Staging / VPS (Docker-first Development)"]
    subgraph Proxy["Public Edge (Staging / Production — R01/R02)"]
      NGINX_P["Nginx Container / Service\nPort 80/443 (HTTPS) -> app:3000\nnoindex header trên Staging"]
    end

    subgraph DockerNet["Private Docker Network (lich-viet-net)"]
      APP_C["Container: app\nNode.js LTS + Next.js Standalone\nInternal Port 3000\nHealthcheck: GET /healthz"]
      DB_C["Container: mysql\nMySQL 8.x LTS\nInternal Port 3306 (Không expose public)\nNamed Volume: mysql_data"]
    end
  end

  DEV["Developer / CI Runner\nChạy make up / docker compose\n(Không cần cài Node/pnpm/MySQL trên host)"] -- "make test / make build / make migrate" --> APP_C
  NGINX_P -- "proxy_pass http://app:3000" --> APP_C
  APP_C -- "TCP 3306 (Private)" --> DB_C
```

- **Local Development & CI (Bắt buộc Docker-first theo `A01`/`A04`/`F01`):**
  - Toàn bộ thao tác `dev`, `lint`, `typecheck`, `test`, `migrate`, `seed`, `build` chạy trong container thông qua `Dockerfile`, `docker-compose.yml` và `Makefile`.
  - Không yêu cầu máy host cài đặt trực tiếp Node.js, pnpm hay MySQL.
- **Staging & Production (`ADR-013`, chốt chi tiết ngân sách/domain tại `R01`):**
  - Định hướng **VPS + Docker + Nginx**. Staging bắt buộc gắn `X-Robots-Tag: noindex, nofollow` + kiểm soát truy cập (`R02`, `TC-023`).
  - Container `mysql` chỉ lắng nghe trong mạng Docker nội bộ, tuyệt đối không bind port `3306` ra public interface.

---

## 4. Module Boundaries, Dependency Direction & Cấu trúc Workspace

### 4.1 Chiều Phụ thuộc Bắt buộc (Dependency Rule)
Theo [.agents/rules/01-architecture.md](../.agents/rules/01-architecture.md) và `MASTER_DESIGN.md` (§4.5):

```text
Browser Client (apps/web/src/features, components, lib/api)
    │ (HTTPS /api/v1 — JSON DTO only)
    ▼
Next.js Boundary (apps/web/src/app Pages + Route Handlers)
    │ (Direct TS call in Node.js server runtime — NO internal HTTP fetch)
    ▼
Server Application Services (apps/web/src/server/calendar)
    ├──► ClockAdapter (Asia/Ho_Chi_Minh -> SolarDate)
    ├──► RuleRepository Port (interface) ◄── implemented by ── Infrastructure (apps/web/src/server/db / seed loader)
    └──► packages/calendar-engine (Pure TypeScript Core)
              └── (Chỉ phụ thuộc nội bộ DAG 11 modules từ S03 + astronomy-engine MIT sau AstronomyProvider port)
```

### 4.2 Bảng Trách nhiệm & Ranh giới Cấm (Module Boundary Matrix)

| Layer / Module | Vị trí mục tiêu (sau `G02`) | Trách nhiệm duy nhất | Nghiêm cấm |
|---|---|---|---|
| **UI Features & Components** | `apps/web/src/features/`, `src/components/` | Render DTO, trạng thái loading/empty/error/unavailable, accessibility (`aria-*`, keyboard), gọi typed browser API client | Tự tính ngày âm/Can Chi/tiết khí; import `@prisma/client` hay `src/server/*`; dùng `new Date()` làm nguồn "Hôm nay" chính thức |
| **Typed Browser API Client** | `apps/web/src/lib/api/` | Gọi `fetch` same-origin `/api/v1/calendar/*`, timeout, validate response schema (`Zod`), map lỗi HTTP | Tự tính toán kết quả dự phòng bằng JS khi API lỗi (`AC-05`) |
| **Next.js Pages & Route Handlers** | `apps/web/src/app/`, `src/app/api/v1/` | Parse URL/query/body, validate input ở ranh giới HTTP, chọn HTTP status (`200/308/404/422/429/500/503`), SEO metadata, gọi `CalendarService` | Chứa logic lịch pháp; query Prisma/MySQL trực tiếp từ Page; tự gọi HTTP `/api/v1` từ Server Component |
| **Server Application Services** | `apps/web/src/server/calendar/` | Lấy `todaySolar` từ `ClockAdapter`, resolve `RuleSnapshot` bản `published` từ `RuleRepository`, gọi `CalendarEngine`, gắn `isToday`/DTO/cache tags | Hardcode dữ liệu lịch hoặc trả về bản ghi `draft`/`retired` |
| **RuleRepository & DB Adapter** | `apps/web/src/server/db/` | Đọc/import/publish `RuleSnapshot` & `RuleSource` từ MySQL/Prisma (hoặc file seed đã kiểm checksum theo quyết định `S08`) | Lưu 73.000+ dòng ngày tính toán vào SQL; trộn lẫn dữ liệu giữa hai `rulesVersion` trong cùng 1 request |
| **Calendar Engine** | `packages/calendar-engine/` | 11 module DAG thuần túy (`S03`): validate civil date, JDN, `solarToLunar`, `lunarToSolar`, `getLunarMonthOptions`, `getHolidays`, `canChi`/`solarTerm`/`auspiciousHours` (`FR-07` Gate), `getDayInfo`, `getMonthGrid`, `getYearOverview` | Import `react`, `next/*`, `@prisma/client`, `mysql2`, `node:http`, `fetch`, DOM APIs (`window`, `document`), hoặc gọi `Date.now()` / `new Date()` / đọc `process.env.TZ` |

### 4.3 Cấu trúc Workspace Đề xuất (Chốt chi tiết & scaffold tại `F01` sau `G02`)

```text
lich-viet/
├── apps/
│   └── web/
│       ├── src/
│       │   ├── app/                      # App Router: /, lich-ngay/[date], lich-thang/[year]/[month],
│       │   │                             # lich-nam/[year], doi-ngay-am-duong, ngay-le/[[...year]],
│       │   │                             # gioi-thieu, chinh-sach, api/v1/calendar/*, healthz
│       │   ├── features/                 # Feature UI theo màn hình (home, day, month, year, converter, holidays)
│       │   ├── components/               # Shared UI components (AppShell, DateNavigator, DayHero, Grid...)
│       │   ├── server/
│       │   │   ├── calendar/             # CalendarService, ClockAdapter (Asia/Ho_Chi_Minh), RuleSnapshotResolver
│       │   │   └── db/                   # Prisma client & RuleRepository adapter (server-only)
│       │   ├── lib/
│       │   │   ├── api/                  # Typed browser API client + Zod DTO/error parser
│       │   │   └── seo/                  # Canonical, metadata, sitemap builders
│       │   └── styles/                   # Tailwind & CSS design tokens
│       ├── prisma/                       # schema.prisma, migrations, seed (nếu S08 chốt dùng MySQL runtime)
│       ├── scripts/                      # CLI validate / import / publish / rollback snapshot
│       ├── data/calendar/                # Versioned reviewed source files + manifest + checksums
│       └── tests/                        # integration, API contract, component, Playwright E2E
├── packages/
│   └── calendar-engine/
│       ├── src/                          # 11 module DAG theo S03 (domain, solar, astronomy, lunar, holidays,
│       │                                 # can-chi, solar-terms, culture, day, month, year, index.ts)
│       └── tests/                        # unit, independent fixtures, integration, exhaustive property tests
├── contracts/
│   └── openapi/
│       └── calendar-v1.yaml              # OpenAPI 3.x spec (thiết kế tại S11)
├── infra/                                # Dockerfile, nginx.conf, compose overrides
├── docs/                                 # Toàn bộ tài liệu Design, ADRs, Reviews, Task tracking
├── docker-compose.yml                    # Docker-first dev/test stack (app + mysql)
├── Makefile                              # Chuẩn hóa lệnh make up / test / build / lint trong container
├── pnpm-workspace.yaml
├── .env.example                          # Placeholders only (tuyệt đối không commit .env)
└── AGENTS.md
```

---

## 5. Tech Stack Đề xuất (`TBD-10`) & Kiểm soát License

> **Nguyên tắc tuân thủ:** Mọi thư viện dưới đây giữ trạng thái **`Accepted` (nền tảng)** hoặc **`Proposed` (công cụ hỗ trợ)** cho tới khi hoàn tất kiểm tra version tương thích và chốt tại `S08`/`G02`/`F01`.

| Layer | Công nghệ | Trạng thái (`A04` / `S06`) | License | Vai trò & Lý do lựa chọn |
|---|---|---|---|---|
| **Runtime & Ngôn ngữ** | Node.js LTS + TypeScript (`strict: true`, `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`) | `Accepted` (TS strict) / `Proposed` (pin LTS ở `F01`) | MIT / Apache-2.0 | Đồng nhất ngôn ngữ từ Engine đến UI/API, bắt lỗi biên và `null`/`undefined` lúc biên dịch. |
| **Full-stack Framework** | Next.js (App Router, Server Components, Route Handlers) + React | `Accepted` (Next.js) | MIT | SSR HTML cho SEO (`NFR-03`), tối ưu hybrid render và không cần backend tách rời. |
| **Package Manager** | `pnpm` workspace + `pnpm-lock.yaml` | `Proposed` (`TBD-10`) | MIT | Quản lý monorepo 2 package (`apps/web`, `packages/calendar-engine`) gọn nhẹ không cần Turborepo. |
| **Styling & UI** | Tailwind CSS + CSS Variables Tokens + `shadcn/ui` (Radix/accessible primitives) | `Proposed` (`TBD-10`, `U02`) | MIT | Kiểm soát chặt thiết kế riêng (đỏ son/kem), WCAG 2.2 AA (`NFR-06`), không bloat CSS runtime. |
| **Schema & API Contract** | Zod + OpenAPI 3.x (`contracts/openapi/calendar-v1.yaml`) | `Proposed` (`TBD-10`, `S11`) | MIT | Validate input chặt tại Route Handlers (`422`), đồng bộ DTO giữa server, client và contract tests. |
| **Nhân Thiên văn (Engine)** | `astronomy-engine` (`MIT`, VSOP87 + $\Delta T$) bọc sau port `AstronomyProvider` | `Proposed` (`D-S02-04`) | MIT | Zero sub-dependencies, loại bỏ rủi ro bản quyền phi thương mại; dễ thay bằng Meeus `4A` qua port. |
| **Database & ORM** | MySQL 8.x LTS + Prisma ORM | `Accepted` (MySQL theo v1.2) / `Proposed` (Prisma & chi tiết `S08`) | GPLv2 (Server) / Apache-2.0 (Prisma) | Lưu `RuleSource`, `RuleVersion`, `HolidayRule`, `HolidayOverride`, `active_rule_version` có rollback atomic (`S08`–`S10`). |
| **Testing** | Vitest + React Testing Library + Playwright | `Proposed` (`TBD-10`, `F02`) | MIT / Apache-2.0 | Vitest chạy nhanh cho ~73.000 property tests; Playwright kiểm thử multi-viewport `360–1440px`, keyboard, SSR no-JS. |
| **Code Quality** | ESLint (`no-restricted-imports` boundary rule) + Prettier + `tsc --noEmit` | `Proposed` (`F02`) | MIT | Cưỡng chế ranh giới kiến trúc tự động trong CI. |
| **Container & Edge** | Docker + Docker Compose + Nginx (Production VPS) | `Accepted` (Docker-first & định hướng VPS+Nginx) | Apache-2.0 / BSD-2-Clause | Cô lập môi trường phát triển, loại bỏ sai khác hệ điều hành/timezone host. |

---

## 6. Luồng Dữ liệu Chính & Điểm Nối Sang Các Task `S07`–`S14`

### 6.1 Luồng 1 — Trang chủ `/` và Rollover Nửa đêm Việt Nam (`FR-01`)
1. Browser gửi `GET /` → Next.js Server Component gọi trực tiếp `CalendarService.getTodayView()`.
2. `ClockAdapter` đọc thời gian hiện tại từ hệ thống và chuyển đổi qua `Intl.DateTimeFormat` với `timeZone: "Asia/Ho_Chi_Minh"` sang `SolarDate` (`year`, `month`, `day`).
3. `RuleSnapshotResolver` lấy snapshot `published` đang active (kèm `rulesVersion`) qua `RuleRepository`.
4. `CalendarEngine` tính `getDayInfo(todaySolar)` và `getMonthGrid(todaySolar.year, todaySolar.month)`.
5. Server trả HTML SSR đầy đủ kèm `rulesVersion` và chính sách cache không vượt qua `23:59:59 Asia/Ho_Chi_Minh`; đồng thời ở browser, cơ chế đồng bộ khi focus/visibility/qua `00:00 VN` (chi tiết thiết kế ở `S13`) gọi `GET /api/v1/calendar/today` để làm mới nếu sang ngày mới.

### 6.2 Luồng 2 — Trang Ngày/Tháng/Năm & Lỗi Đường dẫn (`FR-02`, `FR-03`, `FR-04`)
1. Request `GET /lich-ngay/YYYY-MM-DD` (hoặc `/lich-thang/...`, `/lich-nam/...`).
2. Route parser kiểm tra định dạng chuẩn ISO / non-canonical (vd `/lich-thang/2026/2` có thể redirect `308` sang `/lich-thang/2026/02` theo quy tắc chốt ở `S12`; nhưng ngày vô nghĩa như `2026-02-31` hoặc `1900-02-29` **tuyệt đối không normalize**, đi thẳng vào `404` / `SCR-07`).
3. `CalendarService` kiểm tra phạm vi `[minSolarYear .. maxSolarYear]` và gọi Engine. Ngày ngoài phạm vi trả trang hướng dẫn hồi phục `Out-of-Range` (`SCR-07`).
4. HTML trả về có `<link rel="canonical">`, metadata SEO riêng và dữ liệu SSR hoàn chỉnh không cần JS (`TC-017`).

### 6.3 Luồng 3 — Đổi ngày Âm – Dương Hai Chiều (`FR-05`)
1. Người dùng truy cập `/doi-ngay-am-duong` (nhận static/SSR shell kèm `supportedRange` từ `CalendarService.getMeta()`).
2. Khi chọn tab **Âm → Dương** và nhập năm âm, UI gọi `GET /api/v1/calendar/lunar-months/{year}` để nạp chính xác danh sách 12 hoặc 13 tháng (hiển thị rõ `"Tháng X nhuận"` nếu tồn tại và `rangeCoverage` ở hai năm biên `S02`/`S03`).
3. Khi submit form, client gọi `GET /api/v1/calendar/convert/solar-to-lunar` hoặc `lunar-to-solar` (`isLeapMonth=0|1` bắt buộc).
4. Route Handler validate tham số bằng `Zod`, gọi `CalendarService` → `CalendarEngine`:
   - Hợp lệ: trả HTTP `200` + DTO kết quả + link tới `/lich-ngay/YYYY-MM-DD`.
   - Lỗi nhập liệu/biên (`INVALID_DATE`, `INVALID_LEAP_MONTH`, `INVALID_LUNAR_DAY`, `OUT_OF_SUPPORTED_RANGE`): trả HTTP `422` kèm `fields` để UI gắn lỗi ngay cạnh input (`AC-05.3`).
   - Thay đổi input ở client làm xóa/vô hiệu kết quả cũ ngay lập tức (`AC-05.4`).

### 6.4 Liên kết Chuyển tiếp Sang `S07`–`S14`
| Task tiếp theo | Điểm nhận đầu vào từ `S06` |
|---|---|
| `S07` (Data Model MVP) | Chuẩn hóa model `DATA-CORE`, `DATA-REF`, `DATA-CULT` từ `S03`–`S05` và schema cho `RuleRepository` |
| `S08` (Database Decision `ADR-DB-001`) | Đánh giá chốt cách hiện thực `RuleRepository` (file versioned vs MySQL + Prisma runtime) và điều kiện kích hoạt |
| `S09`–`S10` (ERD & Physical DB) | Thiết kế ERD & bảng vật lý MySQL cho `rule_sources`, `rule_versions`, `holiday_rules`, `holiday_overrides`, `calendar_rule_sets`, `active_rule_version` (không tạo migration trước `G02`) |
| `S11` (Interfaces & OpenAPI) | Chuẩn hóa method `CalendarService`, DTO wrapper, `CalendarErrorCode` → HTTP status, `contracts/openapi/calendar-v1.yaml` |
| `S12` (Routing & SEO) | Chốt chi tiết non-canonical redirects, canonical `/ngay-le`, sitemap index chọn lọc, `noindex` cho 404/staging |
| `S13` (Clock, Render & Cache) | Đặc tả chi tiết TTL tới `00:00 Asia/Ho_Chi_Minh`, Next.js cache tags theo `rulesVersion`, client midnight sync, tránh hydration mismatch |
| `S14` (Security & Operations) | Threat model input/route, rate limit `/api/v1`, security headers, structured logging, correlation ID, `/healthz`, backup/rollback |

---

## 7. Kiểm chứng Đáp ứng Yêu cầu Chức năng (`FR`) & Phi chức năng (`NFR`)

| Yêu cầu | Cơ chế Kiến trúc Đáp ứng trong `S06` | Bằng chứng & Task Kiểm chứng |
|---|---|---|
| **`FR-01`–`FR-06` & `NFR-01` (Correctness)** | Một Engine Pure TS (`packages/calendar-engine`) cho cả SSR & `/api/v1`; `ClockAdapter` cô lập `Asia/Ho_Chi_Minh`; `HolidayRule` tách 3 nhóm & `published` only | `S03`–`S05`, `C01`–`C12`, `Q01`–`Q04` |
| **`FR-07` (`P0*`)** | Bọc trong `CulturalInfo<T>` với cờ kích hoạt độc lập + bắt buộc `sourceIds`; thiếu nguồn trả `unavailable` không ảnh hưởng `DATA-CORE` | `ADR-016`, `S04`, `C07`–`C10`, `TC-012` |
| **`FR-12` (Light Mode MVP)** | Tailwind + CSS design tokens trên App Router; không gắn UI toggle Dark Mode ở MVP | `U02`, `W01`, `TC-022` |
| **`NFR-02`, `NFR-04`, `NFR-05` (Performance / CWV / TTFB)** | Không có external runtime API call; không hop HTTP nội bộ khi SSR; `YearOverview` tách khỏi `DayInfo` (tránh N+1); cache on-demand theo `rulesVersion`; không nhồi engine/rule xuống client | `S13`, `W09`, `W14`, `Q07` |
| **`NFR-03` (SEO)** | SSR HTML đầy đủ cho toàn bộ route chính; canonical & sitemap chọn lọc; route lỗi trả 404 thật không index | `S12`, `W14`, `Q07`, `TC-017`–`019` |
| **`NFR-06`, `NFR-07` (A11y & Responsive)** | Kiến trúc Server Components + progressive interactive islands dùng semantic HTML & accessible primitives (`360px`–`1440px`) | `U03`–`U11`, `W01`–`W13`, `Q05`, `Q06` |
| **`NFR-08`, `NFR-11` (Coverage ≥ 95% & Maintainability)** | Engine tách khỏi UI/DB/clock nên unit/property tests chạy thuần Node/Vitest siêu nhanh; ESLint boundary checks ở CI | `F02`, `C01`–`C12`, `Q01` |
| **`NFR-09`, `NFR-10`, `NFR-12` (Availability, Security, Privacy)** | Runtime không phụ thuộc mạng ngoài; MySQL private port 3306; validate Zod ở mọi route; không auth/PII ở MVP; `/healthz` + sanitized error | `S14`, `W15`, `Q08`, `TC-020` |
| **`NFR-13`, `NFR-14` (i18n VN & Compatibility)** | Toàn bộ thuật ngữ & formatter chuẩn tiếng Việt từ Engine/UI; hỗ trợ trình duyệt hiện đại qua Next.js + standard HTML/CSS | `U02`, `W01`, `Q05` |

---

## 8. Rủi ro Kiến trúc, Trade-offs & Câu hỏi Mở (`TBD`)

### 8.1 Rủi ro Kiến trúc & Biện pháp Giảm thiểu

| Rủi ro | Mức độ | Nguyên nhân tiềm ẩn | Biện pháp giảm thiểu trong thiết kế |
|---|---|---|---|
| **Rò rỉ boundary Engine ↔ Web/DB** | Cao | Developer import `@prisma/client` hoặc `Date.now()` vào `packages/calendar-engine`, hoặc tự tính âm lịch trong React component | Tách 2 workspace package; cấu hình `tsconfig` riêng + ESLint `no-restricted-imports` chặn ngay ở `F02` |
| **Hydration Mismatch tại `/` hoặc quanh nửa đêm VN** | Cao | Server render ngày theo `Asia/Ho_Chi_Minh` trong khi Client Component vô tình đọc `new Date()` theo timezone trình duyệt lúc hydrate | Cấm Client Component tự tính ngày "Hôm nay" từ `new Date()`; luôn nhận DTO ngày khởi tạo từ Server Component và đồng bộ qua `/api/v1/calendar/today` (`S13`) |
| **Cache phục vụ nhầm ngày hôm qua sau `00:00 VN`** | Cao | CDN hoặc Next.js Full Route Cache giữ HTML `/` vượt qua ranh giới `00:00:00 Asia/Ho_Chi_Minh` | Thiết lập dynamic SSR / `s-maxage` tính động tới `23:59:59 UTC+7` cho `/` và `/ngay-le` (`S13`, `TC-021`) |
| **Độ trễ mạng ở form Converter (`SCR-05`)** | Trung bình | Mỗi lần đổi năm hoặc submit đều gọi `/api/v1` | Same-origin HTTP keep-alive + cache `lunar-months/{year}` (deterministic) + giữ form mượt và timeout/retry rõ ràng |
| **Sai lệch hợp đồng giữa `S03`, `S05` và `S09`–`S11`** | Trung bình | `S05` đã mở rộng một số trường nghiệp vụ trên `HolidayRule`/`RuleSource` so với phác thảo `S03` | Đồng bộ thống nhất các mở rộng trong `data-model.md` (`S07`) và `interfaces.md` (`S11`) trước `G02` |
| **Chưa chốt cách hiện thực `RuleRepository` ở MVP** | Trung bình | `MASTER_DESIGN.md` v1.2 chọn MySQL trong khi `PLAN TASK.md` (§3) yêu cầu đánh giá MVP stateless vs MySQL tại `S08` | Đóng gói phía sau port `RuleRepository` để không ảnh hưởng Engine, Route Handlers hay UI; chốt dứt điểm tại Gate `S08` |

### 8.2 Danh sách Điểm Chờ Quyết định (`Proposed` / `TBD`)
*(Kế thừa và đồng bộ với [decision-log.md](./project/decision-log.md) — tuyệt đối không ẩn `TBD`)*

1. **`D-S06-01`..`D-S06-05` (`ADR-003-004.md`):** Chờ Reviewer kiểm định ở `S06` và Chủ dự án duyệt tại `S08`/`S15`/`G02`.
2. **`TBD-10` (Tech Stack chi tiết & Hosting):** Các thư viện hỗ trợ (`Tailwind CSS`, `shadcn/ui`, `Zod`, `Prisma`, `Vitest`, `Playwright`, `pnpm`) và quyết định `S08` (`ADR-DB-001`) chờ Chủ dự án chốt; hosting/domain/ngân sách (`ADR-013`, `TBD-01`) chốt trước `R01`.
3. **Các `TBD` liên quan từ Phase trước tiếp tục theo dõi:**
   - `D-S02-01`..`D-S02-05` (`ADR-005-006-007.md`): dải năm `1901–2100` vs `1900–2100`, nhân `astronomy-engine` (`4B`) vs `4A`.
   - `D-S04-01`..`D-S04-03` (`ADR-008.md`): hệ Can Chi, Giờ Tý `H1` vs `H2`, phạm vi bật `FR-07` ở MVP.
   - `D-S05-01`..`D-S05-04` (`ADR-014.md`): phạm vi danh mục `commemoration`/`tradition`, hiển thị Rằm/Mùng 1 và `annotate-swap`.
   - `TBD-04`..`TBD-09`: chuyển sang `S12`, `S13`, `S14`, `U06`, `U10` giải quyết theo đúng lộ trình.

---

## 9. Checklist Tự kiểm tra `S06` (Trước khi chuyển `IN_REVIEW`)

- [x] **AC 1 — Calendar Engine độc lập với Web:** Đã chốt `packages/calendar-engine` pure TS (`ADR-004` & §4), không phụ thuộc Next.js, React, Prisma, network hay system clock; quy định kiểm tra tự động ở `F02`.
- [x] **AC 2 — Đáp ứng FR/NFR, trade-offs và TBD rõ:** Đã so sánh 3 kiến trúc & chiến lược render (§2), vẽ đủ Context / Container-Component / Deployment diagrams (§3), mapping đủ `FR-01`–`FR-07`, `FR-12` và `NFR-01`–`NFR-14` (§7), liệt kê rủi ro và toàn bộ `TBD` (§8).
- [x] **AC 3 — Không mặc định thêm Laravel/Redis/DB:** Đã loại bỏ Laravel, không mặc định thêm Redis/Queue/Auth/CMS, không thiết kế lưu 73.000+ ngày vào DB, và cô lập tầng lưu trữ qua `RuleRepository` để chờ Chủ dự án chốt chi tiết MySQL vs stateless tại Gate `S08`.
- [x] **Tuân thủ Design Phase trước `G02`:** Không scaffold source code, không cài package, không tạo database/migration thật, không bịa dữ liệu lịch.
