# Nghiệm thu UML đặt hàng và thanh toán · 29/11/2026

Căn cứ là bản gốc *BrewLite – Assignment 2, Requirements to Deployment*, VER 1.0, Trường Đại học Sài Gòn, trang in 3–4 và 6. SHA-256 của PDF đã đọc là `3e9f50f3e98ebe966e31ddac1173fdd8eb324facebd7b0782754efb988b7c0ec`. §3.3 xác định ranh giới use case, §4.1–4.2 quy định nội dung hai loại sơ đồ, §4.3 yêu cầu nhất quán với domain và §8 yêu cầu truy đến code và test. Baseline đối chiếu là [main sau PR #47](https://github.com/vohuunghiaah/brewlite/tree/ead9ffa329dfd4187ab68269c1fcdb5777d96832).

## Sáu sơ đồ chính thức

Bắt đầu ở Level 1 để theo một đơn từ menu đến lịch sử. Khi cần giải thích quyết định trong một lần gọi API, mở cặp Level 2 của use case tương ứng. UC-CORE-01 kết hợp hai UC độc lập trong danh mục 13 use case.

| Sơ đồ | Phạm vi | Nguồn | Phóng to | Ảnh | Bản in |
|---|---|---|---|---|---|
| Activity A1 | Level 1 · UC-CORE-01 | [PUML](../diagram/ActivityDiagram-Unified.puml) | [SVG](../diagram/ActivityDiagram-Unified.svg) | [PNG](../diagram/ActivityDiagram-Unified.png) | [PDF](../diagram/ActivityDiagram-Unified.pdf) |
| Sequence S1 | Level 1 · UC-CORE-01 | [PUML](../diagram/SequenceDiagram-Unified.puml) | [SVG](../diagram/SequenceDiagram-Unified.svg) | [PNG](../diagram/SequenceDiagram-Unified.png) | [PDF](../diagram/SequenceDiagram-Unified.pdf) |
| Activity A4 | Level 2 · UC-04 | [PUML](../diagram/ActivityDiagram.puml) | [SVG](../diagram/ActivityDiagram.svg) | [PNG](../diagram/ActivityDiagram.png) | [PDF](../diagram/ActivityDiagram.pdf) |
| Sequence S4 | Level 2 · UC-04 | [PUML](../diagram/SequenceDiagram.puml) | [SVG](../diagram/SequenceDiagram.svg) | [PNG](../diagram/SequenceDiagram.png) | [PDF](../diagram/SequenceDiagram.pdf) |
| Activity A10 | Level 2 · UC-10 | [PUML](../diagram/ActivityDiagram-UC10.puml) | [SVG](../diagram/ActivityDiagram-UC10.svg) | [PNG](../diagram/ActivityDiagram-UC10.png) | [PDF](../diagram/ActivityDiagram-UC10.pdf) |
| Sequence S10 | Level 2 · UC-10 | [PUML](../diagram/SequenceDiagram-UC10.puml) | [SVG](../diagram/SequenceDiagram-UC10.svg) | [PNG](../diagram/SequenceDiagram-UC10.png) | [PDF](../diagram/SequenceDiagram-UC10.pdf) |

## Những điểm đã sửa

- Ở baseline, Activity Unified cao 10.246 đơn vị SVG và Sequence Unified cao 5.581. Cả hai lặp lại nhiều nhánh phục hồi đã có trong UC-10. Bản mới dành Level 1 cho các quyết định khách gặp khi đặt món. Level 2 giữ thời điểm commit, rollback và điều kiện dùng lại giao dịch. [Bộ nguồn và SVG lịch sử](https://github.com/vohuunghiaah/brewlite/tree/ead9ffa329dfd4187ab68269c1fcdb5777d96832/docs/diagram)
- Sơ đồ cũ mô tả giữ payload cùng công việc đối soát bền vững như một bước ghi riêng. Backend lưu Payment, khóa, hash và merchantReference, sau đó worker quét các bản ghi PENDING/REFUND_PENDING. UI giữ khóa trong state của phiên checkout. S10 mô tả replay theo trạng thái thực tế. [PaymentsService][pay] · [MenuPage][ui] · [Worker][worker]
- Lần bồi hoàn do OCC trả 409. Replay khi Payment đã REFUNDED trả 201. Khi trả đơn cũ từ lịch sử, UI dùng các món của đơn đó và giữ giỏ hiện tại. A10/S10 phân biệt các trường hợp này. [Controller][pc] · [UI và kết quả replay][webtests]
- Tách mã nhận món đã lưu khi PAID khỏi ID số ở PENDING. Các khác biệt giữa dữ liệu đã commit và nội dung UI có thể hiển thị được ghi riêng cho Project Leader. [Phiếu đối chiếu implementation](task2-implementation-findings.md)

## Kết quả rà soát Activity theo §4.1

| Sơ đồ | Điểm đã đối chiếu trên nguồn và bản xuất | Kết quả |
|---|---|---|
| Unified | Khách nhập email/mật khẩu trước bước xác thực của BrewLite. Gateway SUCCESS mở TX2. Chỉ nhánh COMMIT PAID hiện mã nhận món. Xung đột kho đi sang bồi hoàn. | PASS |
| UC-04 | JWT/DTO sai trả 401/400 trước TX1. Lỗi sản phẩm, cấu hình hoặc ghi DB trong TX1 đi qua rollback. Tất cả phản hồi về Next.js UI, giữ giỏ cả khi lỗi lẫn khi tạo PENDING. | PASS |
| UC-10 | POST /payments dùng MOMO, VIETQR hoặc CARD. Replay khóa khớp ở trạng thái cuối trả 201 từ Payment cũ. PENDING tra merchantReference, REFUND_PENDING dùng lại refundKey. TX2/TX3/TX4 tách biệt. UI xử lý 201 FAILED/PENDING và phân biệt kết quả bồi hoàn 409 lần đầu với 201 khi replay. | PASS |

A10 dùng bốn swimlane. Nhóm NestJS API và PostgreSQL trong một làn để đọc trọn từng transaction. Khách hàng, Next.js UI và Mock Payment Service có làn riêng. Đã kiểm lại guard, các nút hình thoi và đường về UI trên PDF một trang của cả ba sơ đồ. [PaymentsController][pc] · [PaymentsService][pay] · [PaymentMethod][paymententity] · [MenuPage][ui]

## Ma trận tiêu chí Assignment 2

Các liên kết trong cột bằng chứng mở đúng cặp PlantUML/SVG của bản được kiểm. Phần xuất bản phía trên có thêm PNG và PDF cho từng hàng.

| Tiêu chí đề bài | Sơ đồ | Bằng chứng source/render | Đối chiếu SRS/code | PASS/FAIL |
|---|---|---|---|---|
| §4.1 Initial Node và Activity Final Node | A1, A4, A10 | [Nguồn][A1src] · [SVG][A1], nút đầu và các điểm dừng | [UC §4–6][uc], kết thúc UC-04 tại PENDING, UC-10 trả kết quả cho từng yêu cầu | PASS |
| §4.1 Hành động khách và hệ thống | A1 | [Nguồn][A1src] · [SVG][A1], chọn món → đặt → trả → lịch sử | FR-01–06/11, [MenuPage][ui] | PASS |
| §4.1 Swimlane | A1, A4, A10 | [Nguồn][A4src] · [SVG][A4], khách, UI, API/DB | [Frontend][ui] gọi [OrdersController][oc] | PASS |
| §4.1 Decision, merge, nhánh thành công và lỗi | A1, A4, A10 | [Nguồn][A4src] · [SVG][A4], hợp nhất sau đăng nhập, dừng khi có lỗi | FR-04/05, guard và [TX1][order] | PASS |
| §4.1 Hết hàng | A1, A4, A10 | [Nguồn][A4src] · [SVG][A4], [xung đột khi trả tiền][A10] | FR-05/09, kiểm tra tổng theo productId ở [TX1][order], kiểm tra version/stock ở [TX2][pay] | PASS |
| §4.1 Chưa đăng nhập | A1, A4 | [Nguồn][A1src] · [SVG][A1], giữ giỏ và trở lại checkout khi thành công | FR-04, handleStartCheckout, resumeCheckoutAfterAuth trong [UI][ui] | PASS |
| §4.1 Thanh toán thất bại | A1, A10 | [Nguồn][A10src] · [SVG][A10], FAILED → PAYMENT_FAILED | FR-06/07, [gateway][mock] và [service][pay] | PASS |
| §4.2 Năm lifeline trong UC tích hợp | S1, S10 | [Nguồn][S1src] · [SVG][S1], khách, UI, API, PostgreSQL, mock | FR-05/06, [OrdersService][order], [PaymentsService][pay] | PASS |
| §4.2 Request/response, thứ tự API | S1, S4, S10 | [Nguồn][S1src] · [SVG][S1], GET menu/detail → login nếu cần → orders → payments → history | [UI][ui], [OrdersController][oc], [PaymentsController][pc] | PASS |
| §4.2 JWT và validate dữ liệu | S4, S10 | [Nguồn][S4src] · [SVG][S4], [JWT/DTO/UUID][S10] | FR-04/08, [guard][jwt], [ValidationPipe][pipe], [payment DTO][dto] | PASS |
| §4.2 Transaction khi tạo đơn | S1, S4 | [Nguồn][S4src] · [SVG][S4], BEGIN, cascade, COMMIT hoặc ROLLBACK | FR-05/09, [OrdersService.create][order], [Order.items][entity] | PASS |
| §4.2 Transaction cập nhật kho | S1, S10 | [Nguồn][S10src] · [SVG][S10], TX2 sau gateway SUCCESS, TX3 sau rollback | FR-06/07/09, [finalizeSuccessfulPaymentWithOcc][pay], [migration][migration] | PASS |
| §4.2 Fragment alt thành công/thất bại | S1, S10 | [Nguồn][S1src] · [SVG][S1], SUCCESS, FAILED và kết quả chờ/bồi hoàn | [PaymentStatus][paymententity], [mock][mock] | PASS |
| §4.2 Idempotency khi gửi lại | S1, S10 | [Nguồn][S1src] · [SVG][S1], POST lần hai, [đối chiếu owner/payload][S10] | FR-08, validateIdempotentMatch, unique key và merchantReference | PASS |
| §4.2 Kết quả cuối cho người dùng | S1, S4, S10 | [Nguồn][S10src] · [SVG][S10], vé, từ chối, chờ hoặc thông báo bồi hoàn | FR-06/11, [UI][ui], [ca sử dụng đơn lịch sử][webtests] | PASS |
| §4.2 Nguồn và bản kết xuất | Cả sáu | Bảng 24 tệp phía trên | Sáu nguồn đã qua kiểm tra cú pháp và kết xuất trực quan | PASS |
| §3.3, §4.3, §8 Nhất quán và truy vết | Hai cấp | [UC-04][S4], [UC-10][S10], [Unified][S1] | [RTM](../traceability-matrix.md), [ma trận xuyên lớp](asm2-cross-layer-consistency.md), [class domain](../diagram/ClassDiagram-Conceptual.svg) | PASS |

## Phạm vi đã kiểm tra

PlantUML 1.2025.4 đã kiểm cú pháp (`-checkonly`) và render SVG (`-charset UTF-8 -tsvg`). Chromium mở từng SVG, kiểm biên của mọi nhãn, xuất PNG tỷ lệ 1,7× và PDF vector một trang theo khổ sơ đồ. Sau đó Poppler raster hóa từng PDF. Đã mở và đọc hình của cả sáu trang, so bố cục với PNG, kiểm tra dấu tiếng Việt, tiêu đề, điểm dừng, nhãn nhánh, mũi tên và khung fragment. Đã thu gọn chiều ngang A10 sau lần xem đầu. Render độc lập lại sáu SVG từ nguồn cho kết quả trùng SHA-256 với bản bàn giao. Đã mở từng SVG ở mức zoom 200%. Mọi nhãn nằm trong viewport khi kiểm ở kích thước gốc. PNG/PDF dùng chung nội dung với SVG. Khi trình chiếu toàn bộ chuỗi dài, có thể phóng từng phần theo các thanh phân cách.

Các cuộc gọi HTTP hiển thị trong một lượt có phản hồi riêng. Đối soát nền xét Payment còn chờ sau lượt đó. GET trạng thái chỉ đọc. Hoàn tiền OCC dùng lại refundKey, hủy đơn sau khi xác nhận hoàn và ghi kết quả. Chi tiết mục tiêu như lịch retry bền vững riêng, mất ACK và toàn bộ tổ hợp lỗi DB thuộc [hồ sơ D6/G5](task-5-4-3-evidence.md). Người đọc có thể đối chiếu thiết kế cũ tại baseline ở trên.

**Task 2.1 PASS · Task 2.2 PASS.** Commit sơ đồ e01a87aa đã qua bốn job của [Quality gates](https://github.com/vohuunghiaah/brewlite/actions/runs/46253023876). Bằng chứng này áp dụng cho UML và các phép thử được chạy trong workflow.

D6 **OPEN** cho fault injection còn thiếu. G5 **OPEN** vì POST /orders chưa có idempotency bền vững. C1–C4 tiếp tục áp dụng. Barista, Promotion và Loyalty **DEFERRED**. GAP-03 đã chốt công thức đặc tả. Task 5.4 và ASM2 tổng thể **PARTIAL**. Kết quả CI gắn với từng phiên bản của [PR #48](https://github.com/vohuunghiaah/brewlite/pull/48/checks).

[A1]: ../diagram/ActivityDiagram-Unified.svg
[A1src]: ../diagram/ActivityDiagram-Unified.puml
[S1]: ../diagram/SequenceDiagram-Unified.svg
[S1src]: ../diagram/SequenceDiagram-Unified.puml
[A4]: ../diagram/ActivityDiagram.svg
[A4src]: ../diagram/ActivityDiagram.puml
[S4]: ../diagram/SequenceDiagram.svg
[S4src]: ../diagram/SequenceDiagram.puml
[A10]: ../diagram/ActivityDiagram-UC10.svg
[A10src]: ../diagram/ActivityDiagram-UC10.puml
[S10]: ../diagram/SequenceDiagram-UC10.svg
[S10src]: ../diagram/SequenceDiagram-UC10.puml
[ui]: ../../apps/web/src/app/menu/page.tsx
[uc]: ../requirements/use-case-place-order.md
[oc]: ../../apps/api/src/orders/orders.controller.ts
[pc]: ../../apps/api/src/payments/payments.controller.ts
[order]: ../../apps/api/src/orders/orders.service.ts
[pay]: ../../apps/api/src/payments/payments.service.ts
[mock]: ../../apps/api/src/payments/mock-payment-gateway.service.ts
[worker]: ../../apps/api/src/payments/payments-recovery.worker.ts
[entity]: ../../apps/api/src/orders/entities/order.entity.ts
[paymententity]: ../../apps/api/src/payments/entities/payment.entity.ts
[migration]: ../../apps/api/src/migrations/1732147200000-add-payments-and-stock-occ.ts
[jwt]: ../../apps/api/src/auth/jwt-auth.guard.ts
[pipe]: ../../apps/api/src/main.ts
[dto]: ../../apps/api/src/payments/dto/create-payment.dto.ts
[webtests]: ../../apps/web/tests/review-fixes.test.tsx
