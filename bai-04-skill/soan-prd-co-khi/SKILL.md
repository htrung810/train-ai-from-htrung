---
name: soan-prd-co-khi
description: Soạn PRD (hồ sơ yêu cầu) cho sản phẩm cơ khí, thiết bị bếp inox trước khi vẽ 3D hay ra bản vẽ. Dùng khi người dùng gửi ảnh, bảng thông số hoặc mô tả sản phẩm và muốn thiết kế, làm bản vẽ, BOM, hoặc nói "làm PRD", "chốt yêu cầu", "khách gửi mẫu này".
---

# Soạn PRD cơ khí

Mục tiêu: chốt đủ số liệu trước khi vẽ. Một kích thước đoán sai ở đây thành một tấm inox bỏ đi ở xưởng.

## Quy trình

1. **Đọc nguồn.** Xem hết ảnh, file, mô tả. Liệt kê mọi con số nhìn thấy, ghi rõ lấy từ đâu.
2. **Lập bảng số liệu** theo `mau-prd.md`. Mỗi dòng có một trong ba nguồn:
   - `Khách gửi`: có trong ảnh hoặc file.
   - `Tính ra`: ghi công thức và số đầu vào.
   - `CHƯA CHỐT`: chưa có số. Để trống cột giá trị, kèm một câu hỏi.
3. **Hỏi lại gọn một lượt.** Mỗi câu hỏi có phương án đề xuất và lý do, để người dùng chỉ cần trả lời "đồng ý" hoặc sửa số.
4. **Đọc `loi-hay-gap.md`** và soát PRD theo từng dòng trong đó.
5. **Chạy kiểm tra:** `python scripts/kiem_prd.py <đường dẫn PRD.md>`. Sửa đến khi báo ĐẠT.
6. **Chờ người dùng chốt** rồi mới chuyển sang vẽ 3D hoặc bản vẽ.

## Quy tắc số liệu

- Đơn vị mm, ghi kích thước theo thứ tự rộng × sâu × cao.
- Số nào không có trong nguồn và không tính được thì ghi `CHƯA CHỐT` và hỏi.
- Giữ nguyên con số khách ghi. Nếu hai chỗ mâu thuẫn, nêu cả hai và hỏi chỗ nào đúng.

## Ví dụ một dòng tốt

| Mục | Giá trị | Nguồn |
|---|---|---|
| Kích thước phủ bì | 900 × 600 × 800 mm | Khách gửi: ảnh thông số |
| Độ dày mặt bàn | | CHƯA CHỐT: đề xuất hỏi xưởng đang có sẵn tấm nào |
