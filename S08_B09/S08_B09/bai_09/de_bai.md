# S08-B09 [Giỏi] Thẻ hàng mới về có nhãn góc của Gốm Lam Chiều

- Mức độ: Giỏi (GOOD) · Thời gian dự kiến: 45 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi; được mở lại bài đọc Session 01, 03, 05, 07)
- Kiến thức: Session 01, 03, 05, 07 cùng bóng đổ `box-shadow`, tổng hợp trong một thành phần nhỏ: đặt lại hộp, đệm, viền, bo góc, bóng đổ, bề rộng và căn giữa, định vị nhãn theo thẻ

Tệp phát: `S08_B09.zip`, giải nén rồi mở thư mục `S08_B09/bai_09` (link tải gắn trên LMS)

## 1. Bối cảnh

Xưởng gốm nhỏ Gốm Lam Chiều mỗi tuần đăng một món hàng mới về lên trang. Tuần này là chiếc cốc men lam. Chủ xưởng muốn món hàng nằm trong một thẻ trắng có viền và bóng nhẹ, nhãn "Mới về" ở góc trên bên trái thẻ, xem trên điện thoại không phải kéo ngang. Bài không có hướng dẫn từng bước: bạn tự quyết định thứ tự làm và bộ chọn cho từng quy tắc. Xưởng và mọi tên trong bài là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang đã có đủ nội dung, khung ngữ nghĩa và ảnh `images/coc-men-lam.png`; chưa có lớp, chưa nối CSS. Không đổi câu chữ, không thêm bớt phần tử.
- `kiem_tra.py`: script tự kiểm.
- Bảng màu và phông của xưởng (phông Asap trên Google Fonts, có bộ ký tự tiếng Việt, nhúng đúng độ đậm 400 và 700; danh sách dự phòng `Asap, Arial, sans-serif`):

  | Tên màu | Mã | Tên màu | Mã |
  |---|---|---|---|
  | Nền trang | `#f5f7fa` | Lam (màu chính) | `#2f5d8a` |
  | Chữ chính | `#26313d` | Nâu gạch (giá) | `#9a3412` |
  | Chữ phụ | `#5a6573` | Trắng | `#ffffff` |
  | Bóng thẻ | `rgba(38, 49, 61, 0.15)` | | |

- Bản thiết kế (cột đầu là tên lớp trong bản thiết kế; đổi sang tên lớp CSS: viết thường, khoảng trắng và dấu `/` thành gạch ngang; số trong ngoặc là px):

  | Tên lớp (layer) | Đặt cho | Chữ | Màu chữ | Nền | Bề rộng | Lề | Đệm | Viền, bo góc, bóng |
  |---|---|---|---|---|---|---|---|---|
  | (thân trang) | `body` | Asap 1rem, dòng cao 1.6 | Chữ chính | Nền trang | | | | |
  | (phần đầu trang) | `header` | 1.125rem, 700 | Lam | | | | 1rem 1.25rem | |
  | (nội dung chính, chân trang) | `main`, `footer` | chân trang 0.875rem | chân trang: Chữ phụ | | 90% | `main`: 0 auto; `footer`: 2rem auto | | |
  | (tiêu đề trang) | `h1` | 1.75rem | Lam | | | 1.5rem 0 1rem | | |
  | Product Card | `article` | | | Trắng | 20rem (320) | 0 auto | 3rem 1.25rem 1.25rem | viền 2px nét liền Lam; bo góc 16px; bóng lệch 0 4px, nhòe 12px, màu Bóng thẻ |
  | Badge | đoạn văn "Mới về" | 0.875rem, 700 | Trắng | Lam | | 0 | 0.25rem 0.75rem | bo góc 1rem; ở góc trên bên trái thẻ, cách bên trong viền trên và viền trái 1rem (16) |
  | Product Name | `h2` của thẻ | 1.375rem | | | | trên 0.75rem | | |
  | Product Description | đoạn mô tả | 0.9375rem | Chữ phụ | | | 0.5rem 0 | | |
  | Price | đoạn giá | 1.25rem, 700 | Nâu gạch | | | | | |

## 3. Việc cần làm

1. Trong `starter`, tạo `css/style.css` mở đầu bằng quy tắc đặt lại hộp (`box-sizing: border-box`, `margin: 0`, `padding: 0` cho mọi phần tử); trong `head` thêm ba thẻ nhúng Asap (400, 700), rồi thẻ nối `css/style.css`.
2. Gắn lớp cho các phần tử theo bảng thiết kế.
3. Viết quy tắc cho thân trang, phần đầu trang, nội dung chính, chân trang, tiêu đề trang. Cỡ chữ ghi bằng rem.
4. Viết quy tắc cho Product Card, Product Name, Product Description, Price: bề rộng, căn giữa, đệm, viền, bo góc, bóng đổ.
5. Viết quy tắc Badge và định vị nhãn theo thẻ (thẻ làm điểm tựa). Nhãn không chiếm chỗ trong thẻ; đệm trên 3rem của thẻ để chừa chỗ cho nhãn, nên nhãn không che ảnh.

Quy định kỹ thuật: chỉ dùng kiến thức tới Session 07 và bóng đổ một lớp. Không Flexbox, Grid, `float`, media query, bảng để dàn trang, lớp giả, `!important`, bộ chọn theo `id`, CSS nội tuyến, thẻ `style`, JavaScript; không đặt `z-index` lớn. Quy ước mã: thụt lề 2 khoảng trắng; tên tệp viết thường không dấu; tên lớp tiếng Anh viết thường nối bằng gạch ngang; một khai báo một dòng có dấu chấm phẩy; màu HEX viết thường; thứ tự khai báo trong quy tắc: vị trí, hộp, chữ, màu.

## 4. Kết quả mong đợi

Dự án gồm `index.html` (đã thêm lớp, ba thẻ nhúng phông, thẻ nối CSS), `css/style.css` và `images/`. Trang trông như ảnh dưới (thanh trên cùng của ảnh là tên tab; ảnh để đối chiếu, yêu cầu chấm vẫn theo đề).

| Trường hợp | Dữ liệu đầu vào | Kết quả kỳ vọng |
| :--- | :--- | :--- |
| **Hình hộp của thẻ** | Chọn `article`, ngăn Computed, hình hộp | Bề rộng tính đến viền 320, đệm 48 / 20 / 20 / 20, viền 2; ở 390 px và 1280 px như nhau |
| **Nằm giữa** | Chế độ thiết bị 390 px, rồi 1280 px | Thẻ cách mép trái và mép phải của nội dung chính bằng nhau; không cuộn ngang |
| **Nhãn** | Chọn nhãn "Mới về", so với thẻ | Mép trên nhãn cách bên trong viền trên thẻ 16 px, mép trái cách bên trong viền trái 16 px; nhãn không che ảnh |
| **Bóng đổ** | Ngăn Computed của thẻ, dòng `box-shadow` | `rgba(38, 49, 61, 0.15) 0px 4px 12px 0px` |
| **Tương phản** | Ô màu của `color` trong ngăn Styles | Nhãn 6,88 : 1; giá 7,31 : 1; câu mô tả 5,93 : 1 |

Ở điện thoại (390 px):

![Giao diện mẫu, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu, 1280 px](mau/mau_1280.png)

## 5. Tự kiểm trước khi nộp

Cách chạy script: (1) VS Code, File > Open Folder, chọn thư mục `bai_09`; (2) Terminal > New Terminal; (3) gõ lệnh dưới rồi Enter. Windows báo không có `python` thì thử `py`, macOS thử `python3`.

```text
python kiem_tra.py
```

- [ ] `python kiem_tra.py` báo mọi mục đạt.
- [ ] Trình kiểm W3C (`https://validator.w3.org/nu/`, "file upload"): HTML 0 lỗi, 0 cảnh báo; trình kiểm CSS (`https://jigsaw.w3.org/css-validator/`, "by file upload"): 0 lỗi.
- [ ] Năm trường hợp ở bảng mục 4 cho kết quả như cột "Kết quả kỳ vọng".
- [ ] Mục Rendered Fonts của nhãn, tiêu đề, giá ghi Asap (phông tải từ mạng).
- [ ] Mã thụt lề 2 khoảng trắng; câu chữ của trang không đổi.

Bài còn được chấm bằng một bộ kiểm của giảng viên không công bố (quy tắc nào thật sự thắng ở thẻ và nhãn, điểm tựa của nhãn, bề rộng thẻ và vị trí nhãn đo bằng trình duyệt ở 390 px và 1280 px, bóng đổ, phông và tương phản đo bằng trình duyệt, câu chữ giữ nguyên).

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S08_B09` (ví dụ `CNTT1_IT104_S08_B09`). Gốc kho là các tệp trong `starter`: `index.html`, `css/style.css`, `images/`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
