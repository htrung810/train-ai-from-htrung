"""Kiểm bảng số liệu trong PRD: dòng nào cũng phải có nguồn, dòng chưa chốt phải để trống giá trị.
Dùng: python kiem_prd.py PRD.md     Trả mã 0 khi ĐẠT, 1 khi còn lỗi."""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
NGUON = ("khách gửi", "tính ra", "chưa chốt")


def kiem(chu):
    loi, cho, dem, bang = [], [], 0, False
    for so, dong in enumerate(chu.splitlines(), 1):
        if not dong.strip().startswith("|"):
            bang = False
            continue
        o = [x.strip() for x in dong.strip().strip("|").split("|")]
        if [x.lower() for x in o[:3]] == ["mục", "giá trị", "nguồn"]:
            bang = True
            continue
        if not bang or set("".join(o)) <= set("-: "):
            continue
        dem += 1
        muc, gia, nguon = (o + ["", "", ""])[:3]
        n = nguon.lower()
        if not n.startswith(NGUON):
            loi.append(f"dòng {so}: '{muc}' chưa ghi nguồn (Khách gửi, Tính ra hoặc CHƯA CHỐT)")
        elif n.startswith("chưa chốt"):
            cho.append(muc)
            if gia:
                loi.append(f"dòng {so}: '{muc}' ghi CHƯA CHỐT nhưng lại có giá trị '{gia}'")
        elif not gia:
            loi.append(f"dòng {so}: '{muc}' có nguồn nhưng thiếu giá trị")
        elif n.startswith("tính ra") and not re.search(r"\d.*[=×x*/+\-]|[=×x*/+\-].*\d", nguon):
            loi.append(f"dòng {so}: '{muc}' tính ra nhưng chưa ghi công thức")
    if not dem:
        loi.append("không tìm thấy bảng có ba cột Mục, Giá trị, Nguồn")
    return dem, loi, cho


if __name__ == "__main__":
    dem, loi, cho = kiem(open(sys.argv[1], encoding="utf-8").read())
    print(f"{dem} dòng số liệu, {len(cho)} dòng chưa chốt" + (": " + ", ".join(cho) if cho else ""))
    print("\n".join("LỖI " + x for x in loi) if loi else "ĐẠT")
    sys.exit(bool(loi))
