# Ma Trận Truy Vết Yêu Cầu (Requirements Traceability Matrix - RTM)

### Task 2.1 và 2.2 · 29/11/2026

| SRS → Use Case | Activity | Sequence | Code/API → Test |
|---|---|---|---|
| FR-01–06, FR-11 → UC-CORE-01 (kịch bản tích hợp) | [Unified](diagram/ActivityDiagram-Unified.svg) | [Unified](diagram/SequenceDiagram-Unified.svg) | [Menu, checkout, vé và lịch sử](../apps/web/src/app/menu/page.tsx) → [Chromium end-to-end](../scripts/e2e-mvp-acceptance.mjs) |
| FR-04/05/07/09 → UC-04 | [Đặt hàng](diagram/ActivityDiagram.svg) | [TX1](diagram/SequenceDiagram.svg) | [POST /orders](../apps/api/src/orders/orders.service.ts) → [giá, topping, cộng số lượng](../apps/api/src/orders/orders.service.spec.ts), [HTTP và ownership](../apps/api/src/orders/orders.security.spec.ts) |
| FR-06–09, FR-11 → UC-10 và xác nhận | [Thanh toán](diagram/ActivityDiagram-UC10.svg) | [TX2/OCC và TX3](diagram/SequenceDiagram-UC10.svg) | [POST /payments](../apps/api/src/payments/payments.service.ts) → [PostgreSQL/replay/refund](../apps/api/src/payments/payments.postgres.integration.spec.ts), [giỏ của đơn lịch sử](../apps/web/tests/review-fixes.test.tsx) |

[Nguồn và ba bản xuất của từng sơ đồ, tiêu chí PDF §4.1–4.2](audits/task2-uml-acceptance.md) · [Đối chiếu từng FR với các lớp triển khai](audits/asm2-cross-layer-consistency.md). Các bảng theo sprint bên dưới là snapshot lịch sử.

### Nghiệm thu ASM2 ngày 23/11/2026

[Đối chiếu hiện hành cho từng FR/NFR, use case, UML, frontend, API, schema và test](audits/asm2-cross-layer-consistency.md) · [Quyết định phạm vi C1–C4](audits/asm2-gap-register.md) · [Kết quả theo Task](audits/ASM2-FINAL-ACCEPTANCE-REPORT.md). Các bảng ghi ngày cũ bên dưới là lịch sử.

Cập nhật GAP-03 ngày 23/11/2026: PO duyệt 10.000 VNĐ thực thanh toán = 1 điểm, làm tròn xuống trên từng đơn PAID. Triển khai FR-10 vẫn DEFERRED.

Task 5.4.3 đối chiếu baseline `775a439c` với release `04737fb3`. Task 5.3 PASS cho rollout đã ghi log; Task 5.4 PARTIAL do thiếu biên bản hai sprint và ký nhận ngoài nhóm. FR-05 áp dụng C1, FR-11 áp dụng C4; FR-07 chỉ nghiệm thu luồng thanh toán, FR-10/12 hoãn theo C2–C3. FR-08 bảo vệ thao tác thanh toán; retry tạo đơn còn G5. [Ma trận nghiệm thu NFR và checklist D1–D6/G5](audits/task-5-4-3-evidence.md)

### Kết quả ở release `7d808408` · 21/11/2026

[Ma trận hiện hành theo từng Task, FR-01–13 và NFR-01–07](final-handover-report.md) kết nối SRS và UC với source, test, khoảng trống và người xử lý. [Biên bản AWS](deployment/final-production-acceptance-2026-11-21.md) xác nhận cổng phê duyệt, rollout, digest, migration, restore và smoke.

Các dòng BLOCKED cho host/gate và các cột baseline `main` phía dưới phản ánh thời điểm ghi nhận cũ. Với release này, triển khai production PASS. FR-05 còn sai khác hợp đồng ID/mã nhận món, FR-10 chưa nghiệm thu, FR-12 DEFERRED và NFR-07 PENDING. Phần đóng gói, health và smoke không thay cho phép đo availability.

### Phạm vi bàn giao Assignment 2

**FR-12 — Should Have — NOT IMPLEMENTED / DEFERRED.** Phiên bản bàn giao xác nhận thanh toán và hiển thị mã nhận món. UC-04 tạo đơn PENDING, UC-10 ghi PAID khi thanh toán thành công. Khách có thể đọc lại vé qua API có kiểm tra chủ sở hữu. Trang chủ, Menu, lịch sử và giỏ hàng dùng chung thanh điều hướng.

**Dự án:** Hệ Thống Đặt Đồ Uống Trực Tuyến BrewLite (Assignment 2)
**Phiên bản:** 2.5.0 (Task 2 Complete Handover, UML Verification & Architecture Synchronization)
**Ngày cập nhật:** 17/11/2026 (chỉ đồng bộ trạng thái Task 3.2; giữ baseline chức năng)
**Mục đích:** Truy vết đa chiều từ Yêu cầu chức năng (`FR-01` -> `FR-13`) và Phi chức năng (`NFR-01` -> `NFR-07`) đến Use Case, Thiết kế phân tích UML, Kiến trúc hệ thống, Mã nguồn triển khai và Ca kiểm thử xác minh.

---

### Truy vết triển khai TypeORM sau PR #33 — Task 5.2

| SRS / Use Case | Mã nguồn | Kiểm thử | Bằng chứng |
|---|---|---|---|
| FR-01–03 / UC-01–03 | products.service, menu-controller, menu/page | products.test.mjs, menu-modal-flow.test.mjs, E2E bước 1–5 | Log Node và ảnh menu, tùy chỉnh, giỏ |
| FR-04, FR-05 / UC-07,08,04 | auth.module, orders.service | auth.e2e.spec, orders.service.spec, e2e-security-exceptions | JWT, TX1 và giá mới từ SQL |
| FR-06–09 / UC-04,10 | payments.service, mock-payment-gateway.service | payments.postgres.integration.spec, e2e-security-exceptions | PostgreSQL thật, replay, OCC, bồi hoàn |
| FR-11 / UC-05,06 | orders.controller, menu/page | order-history.test.tsx, e2e-mvp-acceptance bước 11–13 | Ảnh vé và lịch sử, GET /orders/me |
| FR-13 / UC-13, NFR-05 | health.controller, database.ts, products.seed, docker-compose.yml | test-compose.mjs | DB trống, hai lượt setup, HTTP 200 → 503 → 200 |

### Truy vết Sẵn Sàng Phát Hành & Vận Hành An Toàn (Production Readiness & Hardening) — Task 5.4.1

| Hạng mục / Yêu cầu NFR | Mã nguồn & Cấu hình | Kiểm thử & Xác minh | Bằng chứng nghiệm thu | Trạng thái |
|---|---|---|---|---|
| Production Live Baseline Audit | AWS Lightsail `brewlite-production` (commit `49c582bc`) | `smoke-test.mjs`, Docker inspect, TLS check | 4/4 containers healthy, 0 restarts, HTTPS /menu, /api/health 200 (39ms-229ms), Let's Encrypt valid | **AUDIT PASS (LIVE VERIFIED)** |
| Database Schema & Parity Audit | PostgreSQL 16.16 Alpine, volume `app_postgres_data` | TypeORM `showMigrations()`, Catalog inspect | 4/4 migrations applied, 0 pending, 48 entity columns match 100% metadata TypeORM | **SCHEMA PASS (VERIFIED)** |
| Safe Database Restoration Tooling | `scripts/restore-db.mjs` (Streaming psql stdin, fail-closed, ON_ERROR_STOP=1) | `test-deployment-scripts.mjs` (Tests 35–39: Safety & Isolated Docker Integration) | Flag `--confirm-restore-database`, pg_dump header/footer check, isolated container restore, table & row count assertion, credential masking | **IMPLEMENTED & VERIFIED** |
| Reverse Proxy Multi-Domain Hardening | `Caddyfile` (Snippet `(brewlite_proxy)`), `docker-compose.prod.yml` | `test-deployment-scripts.mjs` (Tests 40 & 41: `caddy adapt` & Smoke URL), Live TLS probe | Phân tách `DOMAIN` đơn lẻ & `CADDY_HOSTS` đa tên miền, caddy adapt validate exit 0, HSTS, reverse proxy 3000/3001 | **CONFIG DRIFT RESOLVED** |
| GitHub Environment Approval Gate | `.github/workflows/deploy.yml` (Environment `production`) | `test-deployment-scripts.mjs` (Test 38), GitHub REST API | Required Reviewers, branch restriction `main`, 7 mandatory secrets + 2 variables | **BLOCKED (PENDING ADMIN SETUP)** |
| Release Documentation & Runbooks | `docs/deployment/` | Review tài liệu vận hành | Báo cáo sẵn sàng (10 mục), Checklist phát hành, Runbook sự cố & phục hồi thảm họa | **DOCUMENTATION COMPLETE** |

[Báo cáo sẵn sàng phát hành Task 5.4.1](deployment/production-readiness-report.md) · [Release Checklist](deployment/production-release-checklist.md) · [Release Runbook](deployment/production-release-runbook.md)

### Truy vết triển khai Continuous Delivery / Deployment — Task 5.3

| SRS / Yêu cầu NFR | Mã nguồn & Cấu hình | Kiểm thử & Xác minh | Bằng chứng nghiệm thu | Trạng thái |
|---|---|---|---|---|
| NFR-05 (Container & Packaging) | apps/api/Dockerfile, apps/web/Dockerfile (multi-stage, non-root, Next standalone) | docker build, container startup probe | Image size: API 79.1 MB, Web 74.8 MB; /health & /menu HTTP 200 | **IMPLEMENTED / VERIFIED LOCALLY** |
| NFR-06 (CI/CD Pipeline) | .github/workflows/deploy.yml, .github/workflows/quality.yml | GitHub Actions Quality Gates, GHCR publish, Approval Gate | Quality gates pass 100%, deploy.yml định nghĩa fail-fast & approval gate | **IMPLEMENTED / VERIFIED IN CI** |
| NFR-07 (Khả dụng & Deployment ADR-007) | docker-compose.prod.yml, Caddyfile | scripts/test-deployment-scripts.mjs, scripts/smoke-test.mjs | Caddy 80/443 proxy, đóng 5432 & 3001, RAM limit 1.62GB / 2GB Lightsail | **IMPLEMENTED / VERIFIED LOCALLY** |
| Database Migration Safety | apps/api/src/database.ts, apps/api/src/prepare-database.ts, scripts/backup-db.mjs | test-compose.mjs (2 setup runs), prepare-database.js migrate | Idempotent migrations (4 -> 0), pre-deploy backup, cấm destructive down | **IMPLEMENTED / VERIFIED LOCALLY** |
| Rollback Strategy | scripts/rollback.mjs, scripts/smoke-test.mjs | test-deployment-scripts.mjs | Tự động rollback khi smoke test fail; bảo toàn postgres_data volume | **IMPLEMENTED / VERIFIED LOCALLY** |
| Production Live Deployment | AWS Lightsail Single-VM | Chờ cấu hình SSH Secrets thật | Dry-run & staging syntax verified; production deploy gate BLOCKED chờ secrets | **BLOCKED (PENDING HOST SECRETS)** |

[Báo cáo và bằng chứng Task 5.3](task-5-3-completion-report.md). [Báo cáo và bằng chứng Task 5.2](task-5-2-completion-report.md). Các bảng dưới đây ghi nhận baseline lịch sử Task 2–3.

### Ghi Nhận Hiện Trạng Kỹ Thuật (Engineering Baseline & Audit Scope)
1. **Nghiệm thu Thiết kế UML (Task 2 Handover — DESIGN VERIFIED):**
   - **Task 2.1 (Activity Diagram):** Đã nghiệm thu (PASS) qua PR #19 (commit `acb9a5ea`), phân tách ranh giới 5 swimlanes và 2 giao dịch độc lập: TX1 tạo đơn `PENDING` (`ActivityDiagram.puml`), TX2 thanh toán & trừ kho OCC -> `PAID` (`ActivityDiagram-UC10.puml`) và sơ đồ hợp nhất (`ActivityDiagram-Unified.puml`).
   - **Task 2.2 (Sequence Diagram):** Đã nghiệm thu (PASS) qua PR #20 (commit `eeb51b13`), mô hình hóa worker activation theo event `due-work`, xử lý thất bại OCC và phục hồi trạng thái (`SequenceDiagram.puml`, `SequenceDiagram-UC10.puml`, `SequenceDiagram-Unified.puml`).
   - **Task 2.3 (Class Diagram):** Đã nghiệm thu (PASS) qua PR #21 (commit `ee090814`), chuẩn hóa mô hình lớp miền bằng Mermaid (`ClassDiagram-Conceptual.mmd`) và kết xuất SVG chính thức.
   - Toàn bộ 14 tệp sơ đồ chuẩn trong `docs/diagram/` là nguồn chuẩn duy nhất, không được tự ý sửa đổi.

2. **Minh bạch hóa hai nền tảng mã nguồn (Dual-Baseline Principle):**
   - **Nhánh `main` (commit `ee090814`):** Đóng vai trò là baseline TypeORM MVP tối thiểu. Triển khai danh mục sản phẩm (`ProductsModule`) và tạo đơn hàng cơ bản (`OrdersModule`). Các tính năng như Tùy biến size/topping (`FR-02`), Xác thực JWT (`FR-04`), Thanh toán (`FR-06`), State Machine (`FR-07`), OCC (`FR-09`), Health Check (`FR-13`) chưa có mã nguồn trên `main`.
   - **Nhánh tính năng `feature/sprint1-mvp-foundation` & `feature/sprint2-full-flow` (PR #7, PR #9):** Đã hiện thực hóa toàn diện nghiệp vụ Đặt đồ uống với Prisma ORM, kiểm soát đồng thời OCC, thanh toán idempotent và bộ test đầy đủ. Các kết quả kiểm thử trên nhánh feature được ghi nhận theo bằng chứng lịch sử và đối chiếu trong báo cáo kiểm toán [GAP & Nền tảng ORM](audits/task2-to-task3-gap-audit.md).

3. **Phân định rõ ranh giới giữa Task 2, Task 3 và Triển khai chức năng:**
   - **Task 2 (Phân tích & Thiết kế UML):** Đã hoàn thành và đạt trạng thái **DESIGN VERIFIED** thông qua bộ 14 sơ đồ chính thức trong `docs/diagram/`.
   - **Task 3 (Thiết kế Kiến trúc Hệ thống & Deployment Diagram):** PR #23 đã merge; Task 3.2 cập nhật AWS Lightsail: **AWS PLATFORM SELECTED / INSTANCE PROVISIONED / APPLICATION DEPLOYMENT PENDING**. Xem [truy vết deployment](architecture/README.md#56-traceability-mapping--uml--architecture--code).
   - **Triển khai chức năng thực tế:** Được đánh giá và kiểm chứng độc lập theo từng FR (`FR-01` -> `FR-13`) giữa hai baseline; tuyệt đối không suy diễn việc hoàn thành thiết kế UML thành hoàn thành triển khai mã nguồn hay hoàn tất kiến trúc toàn diện.

---

## 1. Định Nghĩa Trạng Thái Kiểm Chứng (Verification Status Definitions)

- **`DESIGN VERIFIED`:** Tài liệu yêu cầu, kịch bản nghiệp vụ và các sơ đồ thiết kế UML (Activity, Sequence, Class, Use Case) hoặc ADR liên quan đã hoàn thành, chuẩn hóa ngữ nghĩa và được nghiệm thu chính thức (PASS).
- **`IMPLEMENTED / TEST VERIFIED`:** Đã có mã nguồn hoạt động trên nhánh được đánh giá, có ca kiểm thử tự động (Unit / E2E / Integration) thực thi thực tế đạt kết quả PASS trong hệ thống CI và có bằng chứng cụ thể.
- **`PARTIAL`:** Đã có mã nguồn hoạt động ở mức cơ bản hoặc giao diện/logic sơ bộ nhưng chưa có automated tests độc lập trên nhánh đó, hoặc tính năng mới chỉ được hoàn thiện đầy đủ trên nhánh tính năng (feature branch) mà chưa sáp nhập vào `main`.
- **`NOT IMPLEMENTED`:** Hoàn toàn chưa có mã nguồn triển khai trong phạm vi nhánh được đánh giá.
- **`NOT VERIFIED`:** Tính năng đã có mã nguồn hoặc được đề xuất, nhưng chưa chạy bài kiểm thử đo đạc chính thức hoặc số đo lịch sử chưa được tái kiểm chứng trên môi trường chuẩn.
- **`PENDING APPROVAL`:** Tính năng hoặc quy tắc nghiệp vụ đang chờ quyết định chính thức từ Product Owner (PO).

---

## 2. Bảng Truy Vết Yêu Cầu Chức Năng (Functional Requirements Traceability)

| Mã YC | Tên yêu cầu nghiệp vụ | Use Case ánh xạ | Thiết kế & Sơ đồ UML liên quan | Hiện trạng Nhánh `main`<br>*(TypeORM Baseline)* | Hiện trạng Nhánh Feature<br>*(Prisma Baseline: Sprint 1 & 2)* | Trạng thái `main` | Trạng thái Feature Branch |
|:---:|---|:---:|---|---|---|:---:|:---:|
| **FR-01** | Xem menu đồ uống, lọc danh mục | `UC-01` | - [SRS §2](requirements/srs.md#2-hệ-thống-yêu-cầu-chức-năng-functional-requirements---fr)<br>- [UCD Overview](requirements/use-case-overview.puml)<br>- [Class Diagram](diagram/ClassDiagram-Conceptual.mmd) | - Nhánh `main`: `GET /products` và menu UI cơ bản.<br>- PR #27: Hoàn thiện trạng thái loading, empty, error & retry; 14 tests backend, 11 tests frontend PASS 100%. | - Code: `GET /products`, UI filter category danh mục phong phú.<br>- Test: Jest unit test + E2E pass 100%. | **IMPLEMENTED / TEST VERIFIED (PR #27)** | **IMPLEMENTED / TEST VERIFIED** |
| **FR-02** | Xem chi tiết, chọn size/topping | `UC-02` | - [SRS §2](requirements/srs.md#2-hệ-thống-yêu-cầu-chức-năng-functional-requirements---fr)<br>- [Use Case Spec](requirements/use-cases.md)<br>- [Class Diagram](diagram/ClassDiagram-Conceptual.mmd) (Enum `ProductSize`, quan hệ `OrderItem`) | - Task 5.1.1: Đã hoàn thiện tùy biến Size (`SMALL`, `MEDIUM`, `LARGE`), tùy chọn toppings, Quick Selectors mức đường (0-100%) và mức đá (Không đá / Ít đá / Đá đầy), ghi chú món, modal tùy chỉnh tính giá real-time, validation backend (chống duplicate toppings) và kiểm thử tự động. Migration `AddCustomizationAndNoteToOrderItems` tuân thủ chính sách Forward-Only Migration.<br>- Test: 33 tests backend (7 suites trong CI với mock DataSource), 21 tests frontend (14 node tests + 7 React component tests) PASS 100%. | - Code: Enum `ProductSize` (`SMALL`, `MEDIUM`, `LARGE`), trường `toppings: Json` trong Prisma `OrderItem`, modal UI chọn size/topping tính lại giá real-time.<br>- Test: DTO validation test pass. | **IMPLEMENTED / TEST VERIFIED (Task 5.1.1)** | **IMPLEMENTED / TEST VERIFIED** |
| **FR-03** | Quản lý giỏ hàng & Tính tổng tiền | `UC-03` | - [SRS §2](requirements/srs.md#2-hệ-thống-yêu-cầu-chức-năng-functional-requirements---fr)<br>- [Use Case Spec](requirements/use-cases.md)<br>- [Activity Diagram](diagram/ActivityDiagram.puml) | - Task 5.1.1: Đã hoàn thiện Slide-over Cart Drawer chuẩn Figma (trượt cạnh phải, focus trap, Escape, khóa cuộn trang, A11y inert và aria-hidden khi đóng, hoàn trả focus khi đóng), mô hình `CartItem` chi tiết (nhóm cấu hình trùng, tách cấu hình khác, badge size, topping pills, tăng/giảm số lượng, xóa món, xóa giỏ, tính tổng tiền); giỏ hàng giữ nguyên khi tạo đơn PENDING và ngăn ngừa gửi đơn lặp client-side guard theo quy chuẩn UC-04.<br>- Test: 21 tests frontend PASS 100%. | - Code: Client cart store (Zustand/Context) tích hợp giỏ hàng, khuyến mãi, checkout flow.<br>- Test: Playwright E2E UI test pass trên PR #9. | **IMPLEMENTED / TEST VERIFIED (Task 5.1.1)** | **IMPLEMENTED / TEST VERIFIED** |
| **FR-04** | Đăng ký, đăng nhập & JWT | `UC-07`<br>`UC-08` | - [ADR-001](architecture/adr/adr/001-modular-monolith.md)<br>- [Sequence Diagram](diagram/SequenceDiagram.puml) (Xác thực JWT)<br>- [Class Diagram](diagram/ClassDiagram-Conceptual.mmd) | - Code: **Chưa có module Auth** trên `main`.<br>- Test: Không có. | - Code: `apps/api/src/auth/` (`auth.controller.ts`, `jwt-auth.guard.ts`), `User` model, Bcrypt salt 10.<br>- Test: `auth.service.spec.ts` pass 100%. | **NOT IMPLEMENTED** | **IMPLEMENTED / TEST VERIFIED** |
| **FR-05** | Tạo đơn hàng (Order Creation) | `UC-04` *(Khởi tạo PENDING)* | - [SRS §2](requirements/srs.md#2-hệ-thống-yêu-cầu-chức-năng-functional-requirements---fr)<br>- [Đặc tả chi tiết UC-04](requirements/use-case-place-order.md)<br>- [Activity Diagram UC-04](diagram/ActivityDiagram.puml)<br>- [Sequence Diagram UC-04](diagram/SequenceDiagram.puml) | - Task 5.1.1: `POST /orders` hỗ trợ `size`, `toppings` và ghi chú món `note`, backend tính giá độc lập, lưu vào `OrderItem`, tạo đơn `PENDING` (chưa thanh toán / trừ kho; thanh toán và trừ kho thuộc UC-10 độc lập). Chống gửi đơn lặp bằng React client-side guard (`pendingOrder`) trong phạm vi UC-04 (hoàn toàn phân biệt với Idempotency thanh toán UC-10). Migration áp dụng chính sách Forward-Only nghiêm cấm auto rollback.<br>- Test: 33 tests backend trong CI (7 suites bao gồm `orders.service.spec.ts`, `orders.e2e.spec.ts`, `migration-order-items.spec.ts` với mock DataSource) PASS 100%. | - Code: `POST /orders`, hỗ trợ UUID, sinh `orderCode` (#BL-xxxx), tạo Order PENDING; trừ kho thuộc UC-10 theo thiết kế mục tiêu.<br>- Test: `orders.service.spec.ts` pass 100%. | **IMPLEMENTED / TEST VERIFIED (UC-04 PENDING Scope - Task 5.1.1)** | **IMPLEMENTED / TEST VERIFIED** |
| **FR-06** | Thanh toán không tiền mặt mô phỏng | `UC-10` *(Độc lập trên đơn PENDING)* | - [ADR-003](architecture/adr/adr/003-mock-payment.md)<br>- [Activity Diagram UC-10](diagram/ActivityDiagram-UC10.puml)<br>- [Sequence Diagram UC-10](diagram/SequenceDiagram-UC10.puml)<br>- [Class Diagram](diagram/ClassDiagram-Conceptual.mmd) | - Code: **Chưa có module Payments** trên `main`. Đơn tạo xong ở trạng thái tĩnh `PENDING`.<br>- Test: Không có. | - Code: `POST /payments`, `payments.service.ts` mô phỏng ví/thẻ, chuyển trạng thái `PAID`.<br>- Test: `payments.service.spec.ts` pass 100%. | **NOT IMPLEMENTED** | **IMPLEMENTED / TEST VERIFIED** |
| **FR-07** | Quản lý trạng thái đơn (State Machine) | `UC-04`<br>`UC-10`<br>`UC-12` | - [Use Cases Spec §4.1](requirements/use-cases.md#41-bảng-ma-trận-chuyển-đổi-trạng-thái-hợp-lệ-asserttransition)<br>- [Activity Diagram](diagram/ActivityDiagram.puml)<br>- [Activity Diagram UC-10](diagram/ActivityDiagram-UC10.puml)<br>- [Class Diagram](diagram/ClassDiagram-Conceptual.mmd) (Enum `OrderStatus`) | - Code: Chỉ có một trường văn bản tĩnh `status: varchar(20) = 'PENDING'` trong `Order` entity. **Hoàn toàn không có State Machine logic**, không có bảng chuyển trạng thái, không có hàm `assertTransition`.<br>- Test: Không có. | - Code: `order-state-machine.ts` kiểm soát nghiêm ngặt `PENDING -> PAID -> PREPARING -> READY -> COMPLETED` / `CANCELLED` / `PAYMENT_FAILED`.<br>- Test: `order-state-machine.spec.ts` pass 100%. | **NOT IMPLEMENTED** | **IMPLEMENTED / TEST VERIFIED** |
| **FR-08** | Thanh toán Idempotent (Chống trùng) | `UC-10` | - [ADR-003](architecture/adr/adr/003-mock-payment.md)<br>- [Activity Diagram UC-10](diagram/ActivityDiagram-UC10.puml)<br>- [Sequence Diagram UC-10](diagram/SequenceDiagram-UC10.puml)<br>- [Audit Report](audits/task2-to-task3-gap-audit.md) (GAP-02) | - Code: **Phân biệt rõ ràng:** Task 5.1.1 chỉ triển khai client-side guard cho UC-04 (ngăn gửi lại cùng đơn hàng khi đơn đang PENDING). Cơ chế Server-side Idempotency Key cho thanh toán UC-10 (chống trừ tiền đúp khi thanh toán) hoàn toàn độc lập và thuộc phạm vi Task 5.1.2.<br>- Test: 1 React component test cho client guard UC-04 pass. | - Code: Unique constraint `idempotencyKey` trong bảng `Payment`.<br>- Ghi chú: Frontend chưa lưu key vào sessionStorage ([GAP-02](audits/task2-to-task3-gap-audit.md#22-gap-02-khóa-chống-trùng-lặp-phía-client-client-idempotency-key)).<br>- Test: `payments.service.spec.ts` pass. | **CLIENT-SIDE GUARD UC-04 (Task 5.1.1)** | **PARTIAL** |
| **FR-09** | Kiểm soát tồn kho đồng thời (OCC) | `UC-04` *(Kiểm tra)*<br>`UC-10` *(OCC trừ kho)* | - [Activity Diagram UC-10](diagram/ActivityDiagram-UC10.puml)<br>- [Sequence Diagram UC-10](diagram/SequenceDiagram-UC10.puml)<br>- [Class Diagram](diagram/ClassDiagram-Conceptual.mmd) (`Product.version`) | - Code: Chỉ có cờ boolean `isAvailable` trên `Product`. **Hoàn toàn không có OCC**, không có cột `version`, không quản lý số lượng tồn kho `stock`.<br>- Test: Không có. | - Code: Cột `version` (Int) và `stock` (Int) trên `Product`, transaction kiểm tra version chống overselling.<br>- Test: Concurrency race condition test pass trên PR #9. | **NOT IMPLEMENTED** | **IMPLEMENTED / TEST VERIFIED** |
| **FR-10** | Mã khuyến mãi & Loyalty (Tích điểm & Tra cứu) | `UC-09`<br>`UC-11` | - [SRS §2, §5.2](requirements/srs.md)<br>- [Class Diagram](diagram/ClassDiagram-Conceptual.mmd) (`Promotion`, `LoyaltyTransaction`)<br>- [Audit Report](audits/task2-to-task3-gap-audit.md) (GAP-03) | - Code: **Chưa có** trên `main`.<br>- Test: Không có. | - Code: Model `Promotion`, `LoyaltyTransaction` trong Prisma.<br>- Test: Unit test mã `BREW20` pass; Tích điểm `BR-LOYALTY-01` (10k vs 1k) đang chờ PO duyệt ([GAP-03](audits/task2-to-task3-gap-audit.md#23-gap-03-công-thức-tích-điểm-loyalty-loyalty-points-formula)). Khách tra cứu qua `UC-11`. | **NOT IMPLEMENTED** | **PENDING APPROVAL** |
| **FR-11** | Xác nhận & Lịch sử đơn hàng | `UC-05`<br>`UC-06` | - [SRS §2](requirements/srs.md#2-hệ-thống-yêu-cầu-chức-năng-functional-requirements---fr)<br>- [Use Cases Spec](requirements/use-cases.md) (UC-05, UC-06)<br>- [Sequence Diagram](diagram/SequenceDiagram.puml) | - Code: Modal Next.js hiển thị mã đơn xác nhận; API `GET /orders/:id`. Chưa có trang xem lịch sử đơn cá nhân (`GET /orders/me`).<br>- Test: Chưa có automated test trên `main`. | - Code: `GET /orders/me` có JWT protection; giao diện Next.js hiển thị danh sách đơn đã đặt.<br>- Test: Anti-IDOR test pass. | **PARTIAL** | **IMPLEMENTED / TEST VERIFIED** |
| **FR-12** | Cập nhật tiến độ pha chế đơn hàng | `UC-12` | - [SRS §2](requirements/srs.md#2-hệ-thống-yêu-cầu-chức-năng-functional-requirements---fr)<br>- [Use Cases Spec](requirements/use-cases.md)<br>- [Sequence Diagram Unified](diagram/SequenceDiagram-Unified.puml) (Worker activation) | Tạm hoãn chức năng vận hành quầy. | Giữ đặc tả thiết kế UC-12 để tham chiếu. | **NOT IMPLEMENTED** | **Should Have — NOT IMPLEMENTED / DEFERRED** |
| **FR-13** | Kiểm tra sức khỏe hệ thống (Health Check) | `UC-13` | - [SRS §2](requirements/srs.md#2-hệ-thống-yêu-cầu-chức-năng-functional-requirements---fr)<br>- [ADR-004](architecture/adr/adr/004-logging-healthcheck.md)<br>- [Deployment Diagram](architecture/DeploymentDiagram.svg)<br>- [Audit Report](audits/task2-to-task3-gap-audit.md) (GAP-04) | - Code: `AppController` chỉ có `GET /` trả về `'Hello World!'`. **Chưa có `GET /health`** ([GAP-04](audits/task2-to-task3-gap-audit.md#24-gap-04-endpoint-kiểm-tra-sức-khỏe-health-check-api)).<br>- Test: `app.e2e-spec.ts` kiểm tra `GET /` pass. | - Code: `HealthController` (`GET /health`) trả về status, timestamp, db health.<br>- Test: Smoke test HTTP GET `/health` pass trong CI pipeline. | **NOT IMPLEMENTED** | **IMPLEMENTED / TEST VERIFIED** |

---

## 3. Bảng Truy Vết Yêu Cầu Phi Chức Năng (Non-Functional Requirements Traceability)

| Mã NFR | Tiêu chí kỹ thuật | Giải pháp kiến trúc | Bằng chứng kiểm chứng thực tế | Hiện trạng `main` | Hiện trạng Feature Branches | Trạng thái `main` | Trạng thái Feature Branches |
|:---:|---|---|---|---|---|:---:|:---:|
| **NFR-01** | Thời gian phản hồi API < 500ms | Thiết kế NestJS Modular tinh gọn, truy vấn cơ sở dữ liệu tối ưu | Supertest & Superbench thực tế phản hồi trung bình < 120ms | Truy vấn TypeORM cơ bản phản hồi nội bộ nhanh, nhưng chưa có báo cáo tải chính thức 1000 VU | Smoke test đo thời gian trung bình < 120ms; chưa chạy bài test 1000 VU | **NOT VERIFIED** | **PARTIAL** |
| **NFR-02** | An toàn xác thực & Bảo mật dữ liệu | - Mật khẩu băm Bcrypt Salt $\ge 10$<br>- JWT Guard cho private endpoints<br>- Chống IDOR kiểm tra `userId` | - Unit tests bảo mật<br>- ESLint 0 warning bảo mật | Đã bật `ValidationPipe` toàn cục; chưa có module Auth, Bcrypt, hay JWT Guard | Đầy đủ Bcrypt salt = 10, JWT Guard, Anti-IDOR test pass | **PARTIAL** | **IMPLEMENTED / TEST VERIFIED** |
| **NFR-03** | Trải nghiệm người dùng Mobile-first | Giao diện Next.js tối ưu viewport di động (360px - 430px), touch targets $\ge 44\text{px}$ | Kiểm tra trực quan, Playwright mobile emulation profile, Console 0 hydration error | Đã khắc phục lỗi React Hydration trên `layout.tsx` (Console 0 error) và giao diện responsive cơ bản; tuy nhiên chưa có báo cáo kiểm thử tự động Lighthouse Accessibility $\ge 90/100$ hay Playwright profile chính thức trên `main` | Playwright mobile emulation test pass trên PR #9 | **PARTIAL** | **IMPLEMENTED / TEST VERIFIED** |
| **NFR-04** | Tính toàn vẹn dữ liệu & Kiểm soát đồng thời | - PostgreSQL ACID Transactions<br>- Optimistic Concurrency Control (OCC) với cột `version` | Concurrency race condition test và Database transaction test | Đã có ACID Transaction (`dataSource.transaction`) tạo đơn; chưa có OCC version | PostgreSQL Transaction + Prisma OCC version chặn hoàn toàn overselling | **PARTIAL** | **IMPLEMENTED / TEST VERIFIED** |
| **NFR-05** | Khả năng triển khai & Đóng gói Container | Khởi chạy trọn gói hệ thống (Web, API, DB) qua lệnh `docker compose up` | `docker-compose.yml` khởi chạy thành công 3 container sạch | `docker-compose.yml` và Dockerfile có sẵn tại root; tuy nhiên `main` chưa có endpoint `GET /health` (`GAP-04`) để container hoàn tất health check tự động | Tách biệt cấu hình local/production, build và push image lên GHCR thành công | **PARTIAL** | **IMPLEMENTED / TEST VERIFIED** |
| **NFR-06** | Tự động hóa CI/CD & Khả năng bảo trì | GitHub Actions CI Quality Gate (Install, Lint, Unit Test, Build) & Branch Protection | Workflow CI kiểm tra tự động trên mọi PR và push main; Required Status Checks chặn merge PR khi CI FAIL ([DOC-CI-01](task-4.4-ci-verification.md)) | Pipeline CI tự động 4 bước cho cả API và Web; Required Status Checks đã kích hoạt và bảo vệ nhánh `main` (`strict: true`, `enforce_admins: true`); 26 tests (14 API + 12 Web) PASS; CD staging/production thuộc phạm vi Task 5 | Quality Gate toàn diện (Lint, Test, Playwright, Docker GHCR) pass 100% trên commit `75e4ccd9` của PR #9 | **CI VERIFIED (PASS)** | **IMPLEMENTED / TEST VERIFIED** |
| **NFR-07** | Khả dụng ≥99% trong 7 ngày | Probe frontend/API/PostgreSQL mỗi phút, timeout 5 giây; SRS §3 | Thiết kế phép đo được phê duyệt 16/11/2026; chưa thực thi monitoring | Chưa có hạ tầng monitoring liên tục và bằng chứng uptime thực tế | Chưa tái kiểm chứng môi trường live | **NOT VERIFIED** | **NOT VERIFIED** |

---

## 4. Tổng Hợp & Đánh Giá Nghiệm Thu Kỹ Thuật

1. **Tổng kết nghiệm thu giai đoạn Task 2 và tiến độ Task 3:**
   - **Nghiệm thu Task 2 (Phân tích & Thiết kế UML — DESIGN VERIFIED):** Toàn bộ các yêu cầu chức năng cốt lõi (`FR-01` đến `FR-13`) đã hoàn thành việc mô hình hóa phân tích và thiết kế chi tiết thông qua bộ 14 sơ đồ UML chính thức trong `docs/diagram/` (Activity, Sequence, Class Diagram đạt trạng thái **DESIGN VERIFIED** qua PR #19, PR #20, PR #21). Hệ thống sơ đồ phân định hoàn toàn độc lập giữa việc khởi tạo đơn hàng PENDING (`UC-04`) và thanh toán có điều kiện (`UC-10`), ngăn chặn việc trừ kho hoặc quyết toán tài chính sớm.
   - **Tiến độ Task 3 (Thiết kế Kiến trúc Hệ thống & Deployment Diagram):** PR #23 đã merge. Task 3.2 chọn AWS Lightsail, instance đã provision theo xác nhận nhóm; triển khai ứng dụng production còn chờ kiểm chứng. Xem [kiến trúc deployment](architecture/README.md#5-sơ-đồ-triển-khai-hệ-thống-task-32--uml-deployment-diagram).
   - **Trạng thái triển khai chức năng thực tế:** Từng yêu cầu chức năng (`FR-01` đến `FR-13`) có trạng thái triển khai mã nguồn riêng biệt theo từng FR (được phân định chi tiết tại Bảng 2: `main` hiện chỉ có FR-01, FR-03, FR-05, FR-11 ở mức `PARTIAL`; các FR còn lại là `NOT IMPLEMENTED` trên `main` và đang nằm trên nhánh tính năng thử nghiệm; không suy diễn việc nghiệm thu thiết kế UML thành hoàn tất triển khai mã nguồn).

2. **Các khoảng hở kỹ thuật cần đóng ở giai đoạn triển khai (Gaps Action Plan):**
   - **GAP-01 (Hoàn tiền - Refund):** Mô hình hóa trạng thái bù `REFUND_PENDING` và vòng lặp retry loop đã được đặc tả trong `docs/diagram/ActivityDiagram-UC10.puml` và `SequenceDiagram-UC10.puml`. Nghiệp vụ xử lý ngoại tuyến khi đối soát thất bại (`BR-REFUND-01`) đang ở trạng thái `PROPOSED / PENDING APPROVAL`.
   - **GAP-02 (Lưu trữ Idempotency Key phía Client):** Backend feature branch đã có unique index; Client Next.js cần bổ sung cơ chế lưu `sessionStorage` để tái sử dụng khóa UUID khi người dùng retry/F5.
   - **GAP-03 (Công thức tích điểm thành viên - Loyalty Formula):** Mâu thuẫn giữa 10.000 VNĐ = 1 điểm (SRS) và 1.000 VNĐ = 1 điểm (mã nguồn thử nghiệm) được đánh dấu `PENDING APPROVAL` chờ Product Owner quyết định.
   - **GAP-04 (Endpoint Health Check trên baseline `main`):** Cần bổ sung `GET /health` kiểm tra kết nối PostgreSQL vào `apps/api` trên `main` để hoàn thiện NFR-05 và phục vụ Deployment Diagram Task 3.2.
   - **GAP-05 (Mất phản hồi sau COMMIT giao dịch tạo đơn - Order Retry Idempotency):** Đã được xác nhận định nghĩa chính thức trong SRS v1.4.0 §2.3 và đặc tả UC-04 §4.1. Cơ chế chống tạo đơn trùng khi Client mất kết nối sau COMMIT TX1 là khoảng hở kỹ thuật mở (`OPEN`), cần hoàn thiện ở Task triển khai thông qua việc tra cứu lịch sử đơn hàng hoặc sinh khóa đơn hàng bền vững.
   - Chi tiết phân tích nguyên nhân và khuyến nghị xử lý được lập thành tài liệu chuyên sâu tại [Báo cáo kiểm toán GAP & ORM](audits/task2-to-task3-gap-audit.md).

3. **Hiện trạng CI/CD Quality Gate:**
   - Pipeline GitHub Actions trên nhánh `main` ([Run 43832699668](https://github.com/vohuunghiaah/brewlite/actions/runs/43832699668)) kiểm tra tự động Install → Lint → Unit Test → Build cho cả `apps/api` và `apps/web` đạt trạng thái **SUCCESS**.
   - Báo cáo này cùng các cập nhật RTM v2.5.0 phản ánh chính xác 100% hiện trạng mã nguồn thực tế tại commit `ee090814`.
