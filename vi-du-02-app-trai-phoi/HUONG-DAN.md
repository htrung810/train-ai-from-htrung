# Trải Phôi: hướng dẫn sử dụng

App chạy trên Windows 10/11, không cần cài đặt và không cần mạng. Tải [TraiPhoi.zip trên Google Drive](https://drive.google.com/file/d/1MwvfnHnqnkJZaBRWgNFMUmRcg7EN0lDE/view?usp=sharing) (138 MB), giải nén rồi bấm đúp `TraiPhoi.exe` trong thư mục `TraiPhoi`. Đừng chép riêng file exe.

Windows có thể hiện cảnh báo SmartScreen vì app dùng nội bộ, chưa có chữ ký số.

## Năm bước

1. **Mở file.** Kéo file `.step` vào cửa sổ. Trong Inventor: File > Export > CAD Format > STEP. File `.stl` chỉ xem được hình.
2. **Chọn chi tiết.** App tự tích các tấm tôn. Xem lại nhóm **Cần bạn xem** rồi tích thêm hoặc bỏ bớt. Sửa được mã và tên.
3. **Thông số.** Chọn vật liệu, nhập K (hoặc BD), khổ tấm, khe hở, lề, số bộ. Thanh vàng phía dưới cho biết còn thiếu gì.
4. **Xem phôi.** Xem các phép kiểm và lưu ý ở cột phải.
   - Bấm vào lỗ chưa chốt để đánh dấu **chờ xác nhận**; lỗ đó sang layer riêng, chưa được cắt.
   - **Lật mặt nhìn** khi muốn mặt đẹp quay lên hoặc xuống. Đặt **hướng xước** cho tấm xước.
   - **Xem cách tính** để thấy công thức đã thay số.
5. **Xuất file.** Mỗi lần xuất tạo một thư mục mới.

## Thư mục xuất ra

| File | Dùng cho |
|---|---|
| `1-DXF-cat` | Máy laser, mỗi mã một file, không có kích thước để khỏi cắt nhầm |
| `2-DXF-xep-phoi` | Máy laser, đã xếp lên tấm |
| `3-DXF-ban-ve` | Mở bằng AutoCAD, có kích thước và khung tên |
| `Ban-ve-phoi.pdf`, `Phieu-chan.pdf`, `So-do-xep-phoi.pdf` | In A3 cho xưởng |
| `Bang-vat-tu.xlsx` | Vật tư, đường chấn, lỗ, hàng mua |
| `Bao-cao-kiem-tra.pdf` | Kết quả kiểm từng chi tiết |

## Hệ số K

K sai thì phôi sai, và app không phát hiện được. Trước khi cắt loạt, chấn thử một miếng cho mỗi vật liệu và độ dày, rồi bấm **Tính K từ miếng thử**.

## Hồ sơ xưởng

Nút **Hồ sơ xưởng** giữ khung tên, vật liệu, K, khổ tấm, giới hạn máy laser, chấn, đột và tên layer. Ô nào chưa biết thì để trống: app ghi "chưa kiểm", không tự đoán. Dùng **Lưu hồ sơ ra file** để chép sang máy khác.

Muốn thử nhanh: mở `01-du-lieu-mau/KD500_tong.step`, rồi trong Hồ sơ xưởng mở `01-du-lieu-mau/ho-so-mau-KD500.json`. Số K và khối lượng riêng trong đó là số giả định của ví dụ 1.

## App không làm

Ống, hình nón, gập kín 180°, lỗ loe, gân dập, hốc khoét không thủng. App báo lý do và không xuất chi tiết đó. App cũng không bù bề rộng tia laser: phần mềm của máy laser làm việc này.
