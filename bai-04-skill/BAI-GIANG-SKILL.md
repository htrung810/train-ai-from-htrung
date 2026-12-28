# Bài 4: Skill, sổ tay quy trình cho Claude

Thời lượng gợi ý: 20 phút, gồm 8 phút trình bày và 12 phút thực hành.

## 1. Vì sao skill rất quan trọng

Prompt mất đi khi cuộc trò chuyện kết thúc. Lần sau bạn phải dặn lại từ đầu, và sẽ quên một điều nào đó. Skill giữ lại điều đã dặn thành file, Claude tự lấy ra dùng khi gặp đúng việc.

| | Chỉ dùng prompt | Có skill |
|---|---|---|
| Dặn quy tắc của xưởng | Gõ lại mỗi lần | Viết một lần |
| Nhiều người cùng làm | Mỗi người một kiểu | Chung một chuẩn |
| Gặp lỗi | Sửa lần này, lần sau lặp lại | Thêm một dòng vào skill, lần sau tránh được |
| Kinh nghiệm người giỏi | Nằm trong đầu họ | Nằm trong file, chia sẻ được |

Ví dụ thật trong khoá này: lần đầu dựng cảnh nấu, Claude đặt thức ăn thẳng lên mặt kính lõm. Người làm nghề nhắc: mặt lõm cũng là từ, phải có chảo đáy lõm. Câu nhắc đó giờ là một dòng trong `loi-hay-gap.md`.

## 2. Skill hoạt động thế nào

Skill là một thư mục, bắt buộc có file `SKILL.md`. Claude đọc theo ba bước, cần tới đâu đọc tới đó:

| Bước | Claude đọc gì | Khi nào | Tốn bao nhiêu |
|---|---|---|---|
| 1 | Tên và mô tả | Luôn luôn, lúc bắt đầu | khoảng 100 token mỗi skill |
| 2 | Toàn bộ `SKILL.md` | Khi yêu cầu khớp mô tả | nên dưới 5.000 token |
| 3 | File kèm theo, script | Khi `SKILL.md` chỉ tới | chỉ tính phần được đọc; script chỉ tính kết quả in ra |

Hệ quả:

- **Mô tả quyết định skill có được gọi hay không.** Phải nói cả hai: làm gì, và dùng khi nào, kèm các từ người dùng hay gõ.
- Có nhiều skill cũng không làm Claude chậm đi, vì bình thường chỉ có phần tên và mô tả được nạp.
- Việc cần đúng tuyệt đối (đếm, cộng, so số) nên giao cho script, không để Claude nhẩm.

Nguồn: tài liệu Agent Skills, platform.claude.com/docs, xem ngày 28/12/2026.

## 3. Mổ xẻ skill mẫu `soan-prd-co-khi`

```
soan-prd-co-khi/
  SKILL.md             quy trình 6 bước và quy tắc số liệu
  mau-prd.md           khung PRD để điền
  loi-hay-gap.md       lỗi đã gặp, thêm dần theo thời gian
  scripts/kiem_prd.py  kiểm dòng nào chưa ghi nguồn
```

Sáu bước viết prompt nằm hết trong skill này:

- Rõ ràng: quy trình đánh số.
- Lý do: "một kích thước đoán sai thành một tấm inox bỏ đi".
- Vai trò: tên và mô tả gắn với việc soạn PRD cơ khí.
- Ví dụ: bảng "một dòng tốt".
- Nói làm gì: "ghi CHƯA CHỐT và hỏi" thay cho "đừng bịa".
- Giảm bịa: script báo lỗi khi có số mà không có nguồn.

## 4. Cài và thử

**Claude Code:** chép thư mục vào một trong hai chỗ.

- `C:\Users\<tên>\.claude\skills\` : dùng cho mọi dự án của bạn.
- `.claude\skills\` trong thư mục dự án: dùng chung cho cả nhóm làm dự án đó.

**claude.ai:** tải file `soan-prd-co-khi.zip` lên trong phần cài đặt skill. Cần gói trả phí và bật tính năng tạo file, chạy mã.

Thử: mở cuộc trò chuyện mới, gửi ảnh một sản phẩm và gõ "Khách gửi mẫu này, làm PRD giúp tôi". Nếu Claude không gọi skill, sửa phần mô tả cho gần với cách bạn hay gõ.

## 5. Tự viết skill đầu tiên

Dấu hiệu nên viết skill: bạn dặn cùng một điều đến lần thứ ba.

1. Chọn một việc lặp lại mỗi tuần, có đầu vào và đầu ra rõ.
2. Làm việc đó với Claude một lần cho ra kết quả ưng ý.
3. Bảo Claude: "Viết lại cách vừa làm thành một skill. Hỏi tôi chỗ nào chưa rõ."
4. Đọc kỹ từng dòng, xoá phần chung chung mà Claude vốn đã biết.
5. Thử với ba tình huống: một việc đúng, một việc thiếu số liệu, một việc không liên quan (skill không được chạy).
6. Mỗi lần gặp lỗi mới, thêm một dòng.

Ý tưởng cho nhóm R&D cơ khí: đặt tên file và khung tên bản vẽ, soát DXF trước khi gửi laser, lập BOM theo mẫu công ty, trả lời báo giá.

## 6. An toàn

- Chỉ cài skill tự viết hoặc từ nguồn tin cậy. Skill có thể chứa lệnh chạy trên máy, nên xem nó như cài phần mềm.
- Đọc `SKILL.md` và mọi script trước khi cài skill của người khác.
- Không ghi mật khẩu, giá vốn hay thông tin khách hàng vào skill định chia sẻ.
