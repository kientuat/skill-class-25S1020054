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
    tong = xem_lop()
    assert tong == 2 * HOC_PHI
    print("Tong hoc phi thu duoc:", tong)