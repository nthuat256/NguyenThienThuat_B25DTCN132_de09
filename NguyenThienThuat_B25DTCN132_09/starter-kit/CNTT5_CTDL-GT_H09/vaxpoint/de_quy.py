"""Mục 4.5: các hàm đệ quy."""


def tong_lieu(ds_lieu):
    if len(ds_lieu) == 0:
        return 0
    return ds_lieu[0] + tong_lieu(ds_lieu[1:])


def la_doi_xung(ma):
    if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
