# GAP và quyết định · 23/11/2026, cập nhật nghiệm thu UML ngày 30/11/2026

| ID | Loại / mức | Yêu cầu, phát hiện và bằng chứng | Trạng thái / quyết định |
|---|---|---|---|
| C1 | C / cao | FR-05 từng nêu UUID và mã nhận món tại PENDING. OrdersService lưu integer id; PaymentsService sinh #BL- ở TX2. | FIXED. Project Leader duyệt giữ hợp đồng thực tế; SRS, UC, A/S đã sửa. |
| C2 | C / cao | FR-07/12 yêu cầu quản lý trạng thái. Có state machine thanh toán, thiếu endpoint/role Barista. | DEFERRED. Project Leader duyệt hoãn pha chế; FR-07 vẫn áp dụng cho thanh toán. |
| C3 | C / vừa | FR-10 Should. Không có Promotion/LoyaltyTransaction trong TypeORM. PDF §4.3 yêu cầu cả hai lớp domain. | DEFERRED. Project Leader duyệt hoãn triển khai; giữ lớp trên sơ đồ và nhãn trạng thái. |
| GAP-03 | C / vừa | FR-10, BR-LOYALTY-01. PO đã duyệt ngày 23/11/2026: mỗi 10.000 VNĐ thực thanh toán trên một đơn `PAID` được 1 điểm, làm tròn xuống. | FIXED (quyết định công thức). Triển khai Loyalty vẫn DEFERRED theo C3. |
| C4 | C / vừa | FR-11 ghi /order/confirmation. UI mở OrderConfirmation trong /menu; history dùng hash. | FIXED. Project Leader duyệt hợp đồng điều hướng hiện tại. |
| A1 | A / cao | UI xem mọi success=false là PAYMENT_FAILED, xóa key cả khi gateway còn PENDING. | FIXED. MenuPage giữ trạng thái và key khi đang đối soát; regression test gửi hai lần cùng khóa. Khi replay trả REFUNDED qua HTTP 201, UI cũng hiển thị hoàn tiền và đơn CANCELLED như trường hợp 409. |
| B1 | B / vừa | TX1, HTTP 400/201, key lookup, order detail, domain và deployment khác sơ đồ cũ. | FIXED các nhóm sai khác trong [đối chiếu](asm2-cross-layer-consistency.md); render lại nguồn. |
| B2 | B / vừa | 9 đường dẫn local trong report Task 5.3 thừa một cấp ../. | FIXED. Sửa đích tương đối. |
| A2 | A / vừa | 27.646 dependency files được Git theo dõi mặc dù đã có lockfile và npm ci; 16 file Nest starter không có caller. | FIXED trên audit branch. CI build cả hai app từ lockfile. |
| D1 | D / cao | Thiếu bộ kết quả đúng profile cho NFR-01/03/05/07. NFR-02/06 còn giới hạn bao phủ; NFR-04 có suite PostgreSQL. | OPEN. QA chủ trì, phối hợp Security và Operations theo [bảng tiêu chí từng NFR](task-5-4-3-evidence.md). |
| D2 | D / cao | Tag và [Release v1.0.0](https://github.com/vohuunghiaah/brewlite/releases/tag/v1.0.0) PASS tại merge #44. Sprint Review và Retro cho hai sprint cùng xác nhận clean clone độc lập chưa có minh chứng thực tế. | PARTIAL. PO, nhóm sprint và người nhận ngoài nhóm hoàn thiện từng phiếu theo [checklist](task-5-4-3-evidence.md). |
| D3 | D / vừa | Log Lightsail xác nhận digest khi rollout; HTTPS được kiểm tra lại. Compose chỉ publish 80/443. SSH strict dừng trước xác thực; chưa có bản xuất luật Lightsail hiện hành. | OPEN cho kiểm tra trực tiếp digest, cổng bind và firewall IPv4/IPv6. Operations cung cấp snapshot có thời điểm và đối chiếu theo [checklist](task-5-4-3-evidence.md). |
| D4 | D / vừa | Đã tải log GitHub của 170 run hoàn tất tại snapshot, 399 file theo job. Gitleaks báo 113 kết quả. | FIXED cho snapshot. Cả 113 khớp phần tag 40-hex của tham chiếu image GHCR. 84 so được Git commit cục bộ, 29 là tag lịch sử chưa có object trong clone. Không có finding ngoài nhóm này. |
| D5 | D / vừa | §7.4 video/live demo. | EXCLUDED BY USER — REQUIRED BY ORIGINAL ASSIGNMENT. Chỉ giảng viên có thể miễn yêu cầu gốc. |
| G5 | B / vừa | POST /orders thiếu idempotency. Sau COMMIT TX1 nhưng mất 201, client cần tra lịch sử trước khi tạo lại. | OPEN giới hạn đã ghi trong SRS GAP-05; PDF bắt buộc idempotency ở thanh toán. |
| D6 | D / vừa | Giao thức phục hồi chi tiết có nhiều nhánh mất ACK/COMMIT; chưa có fault injection cho từng nhánh. | OPEN. QA/Backend đối chiếu từng điểm lỗi với trạng thái DB và cổng thanh toán theo [kế hoạch D6/G5](task-5-4-3-evidence.md). PostgreSQL concurrency và restart đã kiểm thử. |

**Nghiệm thu ngày 30/11/2026.** Project Leader chấp nhận bảy sơ đồ theo §4.1–4.3. Task 2.1, 2.2 và 2.3 đều PASS. D6 và G5 tiếp tục OPEN để theo dõi bằng chứng phục hồi và retry tạo đơn. Hai mục này nằm ngoài điều kiện nghiệm thu thiết kế UML. [Biên bản nghiệm thu Task 2](task2-uml-acceptance.md)

**Quyết định phạm vi ngày 29/11/2026.** Tái nghiệm thu Task 2.1–2.2 theo §4.1–4.2 và mức khớp với implementation. D6 theo dõi bằng chứng phục hồi nâng cao. G5 theo dõi nguy cơ tạo hai đơn khi gửi lại POST /orders. Cả hai tiếp tục OPEN. Quyết định C1–C4, trạng thái GAP-03 và phạm vi hoãn giữ nguyên. [Ma trận tiêu chí UML](task2-uml-acceptance.md) · [Quan sát cần Project Leader xem xét](task2-implementation-findings.md)

Phê duyệt riêng từ Project Leader cho 34 remote branch dòng Candidate trong baseline và sáu container rehearsal/PR38. Đã xóa đúng danh sách. Giữ toàn bộ local branch, image và volume cũ.
