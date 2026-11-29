# BrewLite Assignment 2 · Nghiệm thu ngày 23/11/2026, cập nhật UML ngày 30/11/2026

**PARTIAL.** Luồng đặt và thanh toán, migration, seed, kiểm thử Chromium/PostgreSQL, LOCAL cho Postman và HTTPS production đã có bằng chứng thực thi. Chưa thể ký nghiệm thu toàn bộ PDF v1.0 do thiếu biên bản review/retro, xác nhận người ngoài nhóm và bằng chứng NFR. Đã đọc toàn bộ bản gốc “Requirements to Deployment”, Đại học Sài Gòn. PDF §2 yêu cầu thứ tự tạo phẩm; lịch sử PR #12–43 thể hiện các lần hiệu chỉnh và bàn giao tuần tự, dù các nhánh prototype cũ đã có code trước đó.

## Task matrix

| Task | Kết quả | Bằng chứng và giới hạn |
|---|---|---|
| 1.1 | PASS | context-and-scope §§1–5 có vấn đề quầy, sáu nhóm stakeholder và kỳ vọng, scope MVP/mở rộng, assumptions/constraints/risks. Phân hệ khách hàng chạy qua Chromium. |
| 1.2 | PASS đặc tả | SRS có FR-01–13, NFR-01–07, MoSCoW, AC, overview source/SVG; C1–C4 đã duyệt. Kết quả thực thi NFR tách ở RTM. |
| 1.3 | PASS đặc tả | use-case-place-order.md và sơ đồ use-case, actor, trigger, điều kiện, main/alternative/exception, UC-04 tạo PENDING và UC-10 thanh toán. |
| 2.1 | **PASS** | Ba Activity theo §4.1 có swimlane, decision/merge, nhánh thiếu đăng nhập, hết hàng và thanh toán thất bại. [Nguồn, render và ma trận theo tiêu chí](task2-uml-acceptance.md). |
| 2.2 | **PASS** | Ba Sequence theo §4.2 thể hiện JWT/DTO, TX1, TX2/OCC và bồi hoàn TX3/TX4. UC-10 trả 409 khi vừa xung đột, 201 khi replay kết quả hoàn. [Đối chiếu SRS → UC → UML → code → test](asm2-cross-layer-consistency.md). |
| 2.3 | **PASS** | Project Leader chấp nhận nội dung Class Domain theo §4.3. Đã xác minh ký hiệu quan hệ và bội số trên Google Chrome. [Biên bản đối chiếu bảy sơ đồ](task2-uml-acceptance.md). |
| 3.1 | PASS | Nest module + TypeORM, 4 migration, mock gateway, health, config, stdout; 7 ADR có lịch sử lựa chọn/trade-off. |
| 3.2 | PASS sơ đồ | Deployment source/SVG cho LOCAL, CI và Lightsail. Caddy, GHCR, web/api/db, volume, network, port, env và log đều truy được tới cấu hình. |
| 4.1 | PASS | Monorepo, PR, bảo vệ main, README/.env.example, backlog hai sprint, DoD, convention. Issues #1–5 đóng. |
| 4.2 | PASS tài liệu | Docs có source/export và lịch sử review; sửa chín liên kết ở báo cáo Task 5.3, cập nhật RTM và giữ baseline lịch sử. |
| 4.3 | PASS | API list/detail, seed 15 sản phẩm, menu responsive, loading/empty/error và component tests. |
| 4.4 | PASS | PR triggers Install/Lint/Test/Build. GitHub yêu cầu cả hai check API/web, strict=true, enforce_admins=true. [Run lỗi](https://github.com/vohuunghiaah/brewlite/actions/runs/45056240033) và [run xanh](https://github.com/vohuunghiaah/brewlite/actions/runs/45056571129) của PR #44. |
| 5.1 | PASS phạm vi MVP đã duyệt | Menu → size/topping → cart → auth → PENDING → payment → ticket → history. Thanh toán bảo toàn key khi chờ đối soát; Barista/Loyalty/Promotion hoãn. |
| 5.2 | PASS | DB rỗng, bốn migration, seed lặp lại giữ inventory, Jest/PostgreSQL/OCC, Chromium E2E, health khi dừng/khởi động lại DB. |
| 5.3 | PASS cho release đã triển khai | GHCR digest, approved deploy, backup, migration, HTTPS smoke thành công; regression rollout trong CI. Khôi phục production thực tế cần quyền vận hành. |
| 5.4 | PARTIAL | Public frontend/API/health hoạt động. GitHub Release và tag v1.0.0 PASS. Review/retro và ký nhận độc lập BLOCKED. Video/demo: **EXCLUDED BY USER — REQUIRED BY ORIGINAL ASSIGNMENT**. |

## Nghiệm thu Task 2 · 30/11/2026

Project Leader chốt phạm vi thiết kế ở bảy sơ đồ. Đã kiểm đủ 26 tệp nguồn và bản xuất tại phiên bản `29506fd8`. Kết quả nghiệm thu là **Task 2.1 PASS, Task 2.2 PASS, Task 2.3 PASS**. D6 và G5 tiếp tục OPEN. Task 5.4 và ASM2 tổng thể vẫn PARTIAL. [Danh mục và kết quả kiểm tra](task2-uml-acceptance.md) · [Checks của PR bàn giao](https://github.com/vohuunghiaah/brewlite/pull/48/checks)

## Tái nghiệm thu hai bộ sơ đồ · 29/11/2026

Đã đối chiếu đề gốc, sáu nguồn và đủ 18 bản xuất với implementation tại ead9ffa3. Bản sơ đồ e01a87aa đã qua đủ bốn job gồm API, web, Gitleaks và Compose/Chromium/PostgreSQL. D6 và G5 tiếp tục OPEN. Task 5.4 và toàn bộ ASM2 tiếp tục PARTIAL. Project Leader duyệt thay đổi tài liệu trên PR. [Ma trận nghiệm thu và danh mục 24 tệp](task2-uml-acceptance.md) · [CI của commit sơ đồ](https://github.com/vohuunghiaah/brewlite/actions/runs/46253023876) · [Checks của HEAD PR #48](https://github.com/vohuunghiaah/brewlite/pull/48/checks).

## UML, traceability và quyết định

[Ma trận 13 FR và 7 NFR](asm2-cross-layer-consistency.md) nối PDF, UC, sơ đồ, API/DB, frontend và tests. Sáu nhóm sai khác kỹ thuật/biểu diễn được mô tả ở cuối ma trận. [GAP register](asm2-gap-register.md) ghi bốn quyết định C1–C4 đã được Project Leader duyệt, lỗi UI khi gateway chờ, và các tiêu chí bằng chứng còn mở. Tránh cộng số assertion Postman, số bước E2E và số Jest test thành một số ca độc lập.

## Repository và GitHub

[Baseline, danh sách tài liệu và branch](asm2-final-baseline.md). Inventory trước dọn gồm 27.932 file tracked: 27.646 file apps/api/node_modules, 16 file apps/api-temp và 270 file còn lại. Dockerfile và CI cài từ lockfile, không có entry point/import sang starter. Đã bỏ dependency tree khỏi Git và xóa starter trên branch. Danh sách đầy đủ truy được bằng `git show --name-status d136c435`. Giữ toàn bộ source đang chạy, migrations, tests, UML, screenshot/evidence, backup/rollback, lockfile và tài liệu lịch sử. PR #44 sở hữu hồ sơ security/release; README ở nhánh audit chỉ thêm liên kết LOCAL ở phần riêng.

Theo phê duyệt, kiểm tra lại tip + PR rồi xóa nguyên tử 34 remote branch ở các dòng Candidate. Sau dọn còn main, docs/task5-4-release-security-handover (#44), feature/sprint1-mvp-foundation (#7), docs/separate-order-payment-usecases, feature/menu-ui, feature/sprint2-full-flow; thêm nhánh audit khi publish. Các remote-tracking ref chỉ có trong cache local không thuộc danh sách đã xóa.

## LOCAL, Postman và kiểm thử

Project **brewlite-local**, container brewlite-local-web/api/db, port loopback 3000/3001/5432, volume brewlite-local_postgres_data. Đã khởi động với JWT riêng, đổi catalog key local, kiểm tra dữ liệu đơn sau restart DB. Theo phê duyệt đã dừng/gỡ sáu container bộ rehearsal và pr38, giữ image và volume cũ. Network rehearsal/pr38 còn lưu. Volume cũ gồm brewlite_postgres_data, brewlite-rehearsal_postgres_data, brewlite-pr38_postgres_data và volume test cũ; volume vô danh chưa quy chủ được giữ nguyên. CI dùng project/volume UUID riêng, tự xóa sau test. [Hướng dẫn Postman](../testing/postman-local-guide.md).

| Kiểm tra đã chạy | Kết quả |
|---|---|
| API Jest, có PostgreSQL | 16 suite, 130/130 PASS |
| Web Node / Jest component | 14/14 và 80/80 PASS. Đã chạy lại component trong NODE_ENV=test sau sửa PENDING |
| Lint và build | API/web pass trong test-compose --quality |
| Env safety | 9/9 PASS |
| Chromium + PostgreSQL | 14/14 bước; gồm menu, giỏ, xác thực, thanh toán, confirmation và history |
| Exceptions / quyền / đồng thời | 11/11 PASS trong test project |
| Compose local và production | config -q; local có ba container healthy. Test DB health 200 → 503 → 200 |
| Newman 6 | Hai lượt, mỗi lượt 33 request và 63/63 assertion PASS, gồm JWT, 400/401/403/404/409, replay, stock và catalog CRUD fixture |
| Secrets | Gitleaks v8.24.3 git origin/main, 130 commit, 178,39 MB, zero findings với cấu hình checkout #44. Quét riêng toàn bộ 170 run đã hoàn tất tại snapshot, xem D4 |

Lượt API thử trước dọn thiếu PostgreSQL nên có 30 test fail trong suite DB. Lượt component chạy trực tiếp trong container development có một lỗi do test simulator ẩn ở mode đó. Kết quả bảng trên dùng database riêng và đúng NODE_ENV=test. [Run CI độc lập trên checkout sạch](https://github.com/vohuunghiaah/brewlite/actions/runs/45058713827) và [các check của PR #45 theo HEAD mới nhất](https://github.com/vohuunghiaah/brewlite/pull/45/checks).

## Task 5.4.3 · Nghiệm thu sau phát hành

| Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|
| D2 · Phát hành | PASS | GitHub trả tag v1.0.0 tại `04737fb37eb2ea6677253dfb69e405f4725a4a3b`, Release đã công bố lúc 03:26:17 ngày 23/11/2026 (UTC+7), draft=false, prerelease=false. [GitHub Release](https://github.com/vohuunghiaah/brewlite/releases/tag/v1.0.0) |
| 5.3 · Triển khai bản phát hành | PASS | Job Lightsail của workflow_dispatch kết thúc thành công lúc 03:25:34 (UTC+7) trên đúng SHA tag. Log xác nhận backup 26,22 KB, mode 0600, bước migration, DEPLOY_RUNNING cho API và web, sau đó DEPLOY_SMOKE. Hai digest đầy đủ có trong log tại 20:25:31 UTC ngày 22/11. [Job production](https://github.com/vohuunghiaah/brewlite/actions/runs/45064789145/job/137342906899) |
| Baseline hồ sơ | PASS | [PR #46](https://github.com/vohuunghiaah/brewlite/pull/46) đưa main tới `775a439c05b07e1ba06cd9c062dc65f82f68df3b`. Diff từ tag gồm sáu tệp Markdown. Quality trên main đạt; job Lightsail bị skip trong lần push main và lần push tag. [Quality](https://github.com/vohuunghiaah/brewlite/actions/runs/45065617938) · [Delivery main](https://github.com/vohuunghiaah/brewlite/actions/runs/45065617848) · [Delivery tag](https://github.com/vohuunghiaah/brewlite/actions/runs/45066425863) |
| D3 · Hiện trạng vận hành | PARTIAL | Lúc 04:29 ngày 23/11/2026 (UTC+7), GET HTTPS trên brewlite-swe.duckdns.org trả /menu 200 HTML, /api/products 200 với 15 sản phẩm, /api/health 200 với status=ok và database=up. GitHub ghi deployment production gần nhất là 7984521149 tại SHA phát hành. Digest ở thời điểm audit và luật firewall thực tế vẫn OPEN. |
| D2 · Sự kiện sprint và bàn giao | BLOCKED | Hai sprint có backlog. [Mẫu review/retro](../handover/sprint-review-retrospective.md) và [phiếu clone độc lập](../handover/clean-clone-acceptance.md) còn trống. Chưa có biên bản hoặc kết quả của người nhận trong hồ sơ đã rà soát. |
| D1, D6, G5 · Bằng chứng còn thiếu | PARTIAL | [Checklist theo NFR, chủ trì và tiêu chí đóng](task-5-4-3-evidence.md). Ngày 23/11, Task 2.1, 2.2 và 5.4 được ghi PARTIAL. Kết quả bàn giao Task 2 ngày 30/11 được ghi ở bảng trên. |

## Snapshot trước khi phát hành · bằng chứng lịch sử

Ngày 23/11/2026 (Asia/Saigon), GET /menu = 200 HTML, /api/products = 200 (15 sản phẩm), /api/health = 200, database=up. [Frontend](https://brewlite-swe.duckdns.org/menu) · [API](https://brewlite-swe.duckdns.org/api/products) · [Health](https://brewlite-swe.duckdns.org/api/health).

[Deployment 45049566612](https://github.com/vohuunghiaah/brewlite/actions/runs/45049566612) ghi main 4e47d14c35177b94d287f1f3814c9299b896ea5b, pre-deployment backup 17,26 KB, mode 0600, migration và smoke HTTPS. DEPLOY_RUNNING tại rollout ghi API sha256:8b5480f86e1d3eec54edff636f428bdddacd21de3f4fe5db699fdac3fec8b316 và web sha256:c0db6dc0d5ca54da5f96fe4aaf25aad30684ee20bf7a3da092174f61cf4de178. Compose production chỉ publish cổng Caddy; firewall hiện hành và running digest sau rollout chưa được kiểm tra qua host. SSH strict host verification dừng trước xác thực vì known_hosts local thiếu khóa đã ghim cho IPv4 của VM. Main chưa có Git tag/GitHub Release. Không kích hoạt deploy từ đợt audit.

## Kết luận theo phạm vi

| Phạm vi | Trạng thái | Điều kiện còn lại |
|---|---|---|
| Technical readiness | PASS phạm vi MVP đã duyệt | Giới hạn retry tạo đơn sau mất ACK còn OPEN |
| Assignment compliance | PARTIAL | D1, phần còn lại của D2, D3, D6 và G5; D4 đã đóng theo snapshot. D5 giữ ngoại lệ của Project Leader và yêu cầu gốc §7.4 |
| Production readiness | PARTIAL | Production đang phục vụ; NFR thời gian dài, firewall và kiểm chứng host thời điểm audit còn thiếu |
| Documentation readiness | PARTIAL | Hồ sơ sự kiện sprint và bàn giao cần người tham gia thực tế xác nhận |
| Postman readiness | PASS | Chọn LOCAL và điền catalogKey riêng từ .env |

## Kiểm tra lịch sử trên nhánh audit trước phát hành

- Clone GitHub mới tại cc700d6f, chạy test-compose --quality với DB mới. API 130, web 14 + 80, env safety 9, Chromium 14 bước và exceptions 11 ca đều đạt. Harness xác minh volume tạm đã xóa. Đây là phép chạy của auditor; việc người ngoài nhóm ký bàn giao vẫn chờ.
- [CI sau sửa checkout](https://github.com/vohuunghiaah/brewlite/actions/runs/45059209313) chạy đủ API, web và Compose/Chromium/PostgreSQL trên d2593541. Test mới xác minh retry đang đối soát giữ nguyên key và nhận đúng kết quả hoàn tiền.
- GET /menu trên Chromium không tràn ngang tại 360, 390, 430, 768 và 1280 px. Lighthouse 12.8.2 đo accessibility 94/100 trên URL menu production, ghi nhận color-contrast và heading-order. Kiểm tra khả năng kết nối TCP tới cổng 5432 public hết hạn sau 3,5 giây.
- Gitleaks cảnh báo hai dòng lịch sử trong báo cáo này. Cả hai trích cùng một digest SHA-256 của API từ DEPLOY_RUNNING. Đối chiếu theo commit và cột, ghi hai fingerprint chính xác vào .gitleaksignore. Kiểm lại dải commit với cấu hình #44 không còn cảnh báo. Các rule quét vẫn hoạt động trên nội dung khác.

- Quét mặc định Gitleaks 8.24.3 trên 399 file log cấp job thuộc 170 run hoàn tất, tải đủ 170/170. Đã đối chiếu cả 113 vị trí generic-api-key với tham chiếu GHCR dùng tag 40-hex. 84 lần khớp object commit trong clone; 29 lần là tag lịch sử chưa có object cục bộ. Không có cảnh báo nào nằm ngoài tag image. Không đưa log thô hoặc dữ liệu xác thực vào Git.
- Image còn giữ trên Desktop gồm brewlite-local-{api,web}, brewlite-{api,web}, brewlite-pr38-{api,web}, brewlite-rehearsal-{api,web}, brewlite-sim (v1-stable/v2-broken), test-api/test-web:prod, postgres:16-alpine và caddy:2-alpine. Các image không rõ chủ sở hữu tiếp tục được giữ. Chỉ ba service LOCAL chạy thường trực.
