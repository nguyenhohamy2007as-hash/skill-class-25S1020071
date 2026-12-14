# app.py - Mã nguồn khởi đầu
HOC_PHI = 20000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    pass


def xem_lop():
    pass


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")


HOC_PHI = 20000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def _tim_lop(ma_lop):
    for item in lop:
        if item["ma"] == ma_lop:
            return item
    return None


def dang_ky(ma_lop, ma_sv):
    thong_tin_lop = _tim_lop(ma_lop)
    if thong_tin_lop is None:
        return False

    if len(thong_tin_lop["ds_sv"]) >= thong_tin_lop["si_so"]:
        return False

    if ma_sv in thong_tin_lop["ds_sv"]:
        return False


def xem_lop():
    pass


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")


def dang_ky(ma_lop, ma_sv):
    thong_tin_lop = _tim_lop(ma_lop)
    if thong_tin_lop is None:
        return False

    if len(thong_tin_lop["ds_sv"]) >= thong_tin_lop["si_so"]:
        return False

    if ma_sv in thong_tin_lop["ds_sv"]:
        return False

    thong_tin_lop["ds_sv"].append(ma_sv)
    return True
def xem_lop():
    tong_hoc_phi = 0
    for item in lop:
        so_sv_da_dang_ky = len(item["ds_sv"])
        tong_hoc_phi += so_sv_da_dang_ky * HOC_PHI

    return tong_hoc_phi

def xem_lop():
    tong_hoc_phi = 0
    for item in lop:
        so_sv_da_dang_ky = len(item["ds_sv"])
        tong_hoc_phi += so_sv_da_dang_ky * HOC_PHI
        print(
            f"{item['ma']} | {item['ten']} | "
            f"Đã đăng ký: {so_sv_da_dang_ky}/{item['si_so']}"
        )

    return tong_hoc_phi

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    class_cu = _tim_lop(lop_cu)
    class_moi = _tim_lop(lop_moi)

    if class_cu is None or class_moi is None:
        return False

    if ma_sv not in class_cu["ds_sv"]:
        return False

    if len(class_moi["ds_sv"]) >= class_moi["si_so"]:
        return False

    if ma_sv in class_moi["ds_sv"]:
        return False

    return True

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    class_cu = _tim_lop(lop_cu)
    class_moi = _tim_lop(lop_moi)

    if class_cu is None or class_moi is None:
        return False

    if ma_sv not in class_cu["ds_sv"]:
        return False

    if len(class_moi["ds_sv"]) >= class_moi["si_so"]:
        return False

    if ma_sv in class_moi["ds_sv"]:
        return False

    class_cu["ds_sv"].remove(ma_sv)
    class_moi["ds_sv"].append(ma_sv)
    return True