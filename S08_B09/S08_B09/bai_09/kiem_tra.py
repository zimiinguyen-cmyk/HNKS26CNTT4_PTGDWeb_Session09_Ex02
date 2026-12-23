"""Bài tổng hợp tại lớp Session 08 - kiểm dự án "Hàng mới về của Gốm Lam Chiều" (index.html, css/style.css).
    python kiem_tra.py                        kiểm starter/index.html và starter/css/style.css
    python kiem_tra.py duong/dan/index.html   kiểm dự án khác
"""
import sys
from pathlib import Path

_goc = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_goc / ("tools" if (_goc / "tools").is_dir() else "cong_cu")))
try:
    from kiem_css import BaiKiemCss, BonPhia, Bong, DanhSachPhong, DoDai, Vien
except ImportError:
    sys.exit("Không thấy tools/kiem_css.py và kiem_html.py. Giữ nguyên thư mục tools nằm cạnh thư mục bài.")

LAM, CHU, PHU, NEN, TRANG, NAU = "#2f5d8a", "#26313d", "#5a6573", "#f5f7fa", "#ffffff", "#9a3412"
k = BaiKiemCss(__file__, "Bài tổng hợp tại lớp Session 08")

k.nhom("Dự án và trang")
k.co_tep("css/style.css", "Có thư mục css chứa tệp style.css")
k.ten_tep_du_an()
k.bo_khung(tieu_de="Gốm Lam Chiều - Hàng mới về")
k.lien_ket_css()
k.google_fonts({"Asap": [400, 700]}, "Nhúng Google Fonts: Asap 400, 700; có kết nối trước", preconnect=True)
k.thu_tu_link("https://fonts.googleapis.com/css2", "css/style.css", "Thẻ link nhúng phông đứng trước thẻ link nối css/style.css")

k.nhom("Lớp của các thành phần")
k.co_lop("product-card", "Thẻ sản phẩm (article) mang lớp product-card", the="article")
k.co_lop("badge", "Nhãn \"Mới về\" là đoạn văn mang lớp badge", the="p", chua_chu="Mới về")
k.co_lop("product-name", "Tên sản phẩm (h2) mang lớp product-name", the="h2")
k.co_lop("product-desc", "Câu mô tả mang lớp product-desc", the="p", chua_chu="Men lam vẽ tay")
k.co_lop("price", "Giá mang lớp price", the="p", chua_chu="95.000 đồng")
k.ten_lop_quy_uoc()

k.nhom("Các quy tắc theo bản thiết kế")
k.css_reset()
k.quy_tac("body", {"font-family": DanhSachPhong("Asap", "sans-serif"), "font-size": "1rem", "line-height": "1.6", "color": CHU,
                   "background-color": NEN}, "Thân trang: Asap 1rem, dòng cao 1.6, chữ chính, nền trang")
k.quy_tac("header", {"padding": BonPhia("1rem 1.25rem"), "font-size": "1.125rem", "font-weight": "700", "color": LAM},
          "Phần đầu trang: đệm 1rem 1.25rem, 1.125rem, 700, lam")
k.quy_tac("main", {"width": "90%", "margin": BonPhia("0 auto")}, "Nội dung chính: rộng 90%, căn giữa")
k.quy_tac("h1", {"margin": BonPhia("1.5rem 0 1rem"), "font-size": "1.75rem", "color": LAM}, "Tiêu đề trang: lề 1.5rem 0 1rem, 1.75rem, lam")
k.quy_tac(".product-card", {"position": "relative", "width": DoDai("20rem"), "margin": BonPhia("0 auto"), "padding": BonPhia("3rem 1.25rem 1.25rem"),
                            "border": Vien("2px solid #2f5d8a"), "border-radius": DoDai("16px"),
                            "box-shadow": Bong("0 4px 12px rgba(38, 49, 61, 0.15)"), "background-color": TRANG},
          "Thẻ: relative, rộng 20rem, lề 0 auto, đệm 3rem 1.25rem 1.25rem, viền 2px lam, bo góc 16px, bóng đổ, nền trắng")
k.quy_tac(".badge", {"position": "absolute", "top": DoDai("1rem"), "left": DoDai("1rem"), "margin": BonPhia("0"),
                     "padding": BonPhia("0.25rem 0.75rem"), "border-radius": DoDai("1rem"), "font-size": "0.875rem", "font-weight": "700",
                     "color": TRANG, "background-color": LAM},
          "Nhãn: absolute, top 1rem, left 1rem, margin 0, đệm 0.25rem 0.75rem, bo góc 1rem, 0.875rem, 700, trắng trên lam")
k.quy_tac(".product-name", {"margin-top": DoDai("0.75rem"), "font-size": "1.375rem"}, "Tên sản phẩm: lề trên 0.75rem, 1.375rem")
k.quy_tac(".product-desc", {"margin": BonPhia("0.5rem 0"), "font-size": "0.9375rem", "color": PHU}, "Câu mô tả: lề 0.5rem 0, 0.9375rem, chữ phụ")
k.quy_tac(".price", {"font-size": "1.25rem", "font-weight": "700", "color": NAU}, "Giá: 1.25rem, 700, nâu gạch")
k.quy_tac("footer", {"width": "90%", "margin": BonPhia("2rem auto"), "font-size": "0.875rem", "color": PHU},
          "Chân trang: rộng 90%, lề 2rem auto, 0.875rem, chữ phụ")
k.co_chu_rem()

k.nhom("Quy tắc chung")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.khong_css_trong_trang()
k.section_co_tieu_de()
k.moi_anh_va_lien_ket()
k.kiem_tep_css_s08()
k.mau_hex()
k.phong_dung_ma_nhung()
k.phong_co_du_phong()
k.ket_luan()
