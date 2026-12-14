HOC_PHI = 90000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    for item in lop:
        if item["ma"] == ma_lop:
            if len(item["ds_sv"]) >= item["si_so"] or ma_sv in item["ds_sv"]:
                return False
            item["ds_sv"].append(ma_sv)
            return True
    return False


def xem_lop():
    tong_hoc_phi = 0
    for item in lop:
        so_luong = len(item["ds_sv"])
        print(f"{item['ma']} - {item['ten']}: {so_luong}/{item['si_so']}")
        tong_hoc_phi += so_luong * HOC_PHI
    return tong_hoc_phi


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    src = None
    dst = None
    for item in lop:
        if item["ma"] == lop_cu:
            src = item
        if item["ma"] == lop_moi:
            dst = item

    if src is None or dst is None:
        return False
    if ma_sv not in src["ds_sv"]:
        return False
    if len(dst["ds_sv"]) >= dst["si_so"] or ma_sv in dst["ds_sv"]:
        return False

    src["ds_sv"].remove(ma_sv)
    dst["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    assert dang_ky("L01", "SV01") is True
    assert dang_ky("L01", "SV01") is False  # Trùng sinh viên
    assert dang_ky("L01", "SV02") is True
    assert dang_ky("L01", "SV03") is False  # Đủ sĩ số (2)
    assert dang_ky("L99", "SV01") is False  # Lớp không tồn tại
    assert xem_lop() == 2 * HOC_PHI
    assert chuyen_lop("SV01", "L01", "L02") is True   # Chuyển thành công
    assert chuyen_lop("SV01", "L01", "L02") is False  # Không còn ở L01
    assert chuyen_lop("SV02", "L01", "L02") is True   # L02 hiện có 2/3 SV
    assert dang_ky("L02", "SV03") is True             # L02 đủ 3/3 SV
    assert dang_ky("L03", "SV04") is True
    assert chuyen_lop("SV04", "L03", "L02") is False  # L02 đã đầy, giữ nguyên L03
    assert chuyen_lop("SV04", "L03", "L99") is False  # Lớp mới không tồn tại
    assert "SV04" in lop[2]["ds_sv"]

    print("Tong hoc phi cuoi cung:", xem_lop())tong = xem_lop()