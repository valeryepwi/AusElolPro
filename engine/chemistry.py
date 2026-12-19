"""Chemical composition, site-fraction conversions, and ExportData container."""
from dataclasses import dataclass, field
from .constants import MM


@dataclass
class Chem:
    c: float = 0.0
    mn: float = 0.0
    si: float = 0.0
    cu: float = 0.0
    ni: float = 0.0
    mo: float = 0.0
    cr: float = 0.0
    al: float = 0.0
    nb: float = 0.0
    v: float = 0.0
    ti: float = 0.0
    n: float = 0.0
    b: float = 0.0
    s: float = 0.0
    p: float = 0.0

    def copy(self) -> "Chem":
        return Chem(
            c=self.c, mn=self.mn, si=self.si, cu=self.cu, ni=self.ni,
            mo=self.mo, cr=self.cr, al=self.al, nb=self.nb, v=self.v,
            ti=self.ti, n=self.n, b=self.b, s=self.s, p=self.p,
        )

    def correct_chem(self) -> None:
        if self.c == 0.0:
            self.c = 0.001
        if self.mn == 0.0:
            self.mn = 0.01
        if self.si == 0.0:
            self.si = 0.01
        if self.cu == 0.0:
            self.cu = 0.01
        if self.ni == 0.0:
            self.ni = 0.01
        if self.mo == 0.0:
            self.mo = 0.001
        if self.cr == 0.0:
            self.cr = 0.01
        if self.al == 0.0:
            self.al = 0.01
        if self.nb < 0.002:
            self.nb = 0.002
        if self.v < 0.002:
            self.v = 0.002
        if self.ti < 0.002:
            self.ti = 0.0


class Chemistry:
    FE = 0
    MN = 1
    SI = 2
    CR = 3
    NI = 4
    MO = 5
    COUL = 6
    VA = 7

    @staticmethod
    def get_x0(ch: Chem) -> float:
        s_mol = (
            ch.c / MM.C + ch.mn / MM.MN + ch.si / MM.SI + ch.cu / MM.CU
            + ch.ni / MM.NI + ch.mo / MM.MO + ch.cr / MM.CR + ch.al / MM.AL
            + ch.nb / MM.NB + ch.v / MM.V + ch.ti / MM.TI + ch.n / MM.N
            + ch.b / MM.B + ch.s / MM.S + ch.p / MM.P
        )
        s_wt = (
            ch.c + ch.mn + ch.si + ch.cu + ch.ni + ch.mo + ch.cr + ch.al
            + ch.nb + ch.v + ch.ti + ch.n + ch.b + ch.s + ch.p
        )
        return s_mol + (100.0 - s_wt) / MM.FE

    @staticmethod
    def calc_site_fractions(ch: Chem) -> Chem:
        x0 = Chemistry.get_x0(ch)
        xc = ch.c / (MM.C * x0)
        denom = 1.0 - xc
        return Chem(
            c=xc / denom,
            mn=ch.mn / (MM.MN * x0) / denom,
            si=ch.si / (MM.SI * x0) / denom,
            cu=ch.cu / (MM.CU * x0) / denom,
            ni=ch.ni / (MM.NI * x0) / denom,
            mo=ch.mo / (MM.MO * x0) / denom,
            cr=ch.cr / (MM.CR * x0) / denom,
            al=ch.al / (MM.AL * x0) / denom,
            nb=ch.nb / (MM.NB * x0) / denom,
            v=ch.v / (MM.V * x0) / denom,
            ti=ch.ti / (MM.TI * x0) / denom,
            n=ch.n / (MM.N * x0) / denom,
            b=ch.b / (MM.B * x0) / denom,
            s=ch.s / (MM.S * x0) / denom,
            p=ch.p / (MM.P * x0) / denom,
        )

    @staticmethod
    def _init_hyt_p(wt_val: float, y_val: float, thresh: float) -> float:
        return 100.0 * y_val if wt_val >= thresh else 0.0

    @staticmethod
    def calc_site_fractions_p(wt: Chem, yt: Chem) -> Chem:
        return Chem(
            c=yt.c * 100.0,
            mn=Chemistry._init_hyt_p(wt.mn, yt.mn, 0.01),
            si=Chemistry._init_hyt_p(wt.si, yt.si, 0.01),
            cu=Chemistry._init_hyt_p(wt.cu, yt.cu, 0.01),
            ni=Chemistry._init_hyt_p(wt.ni, yt.ni, 0.01),
            mo=Chemistry._init_hyt_p(wt.mo, yt.mo, 0.01),
            cr=Chemistry._init_hyt_p(wt.cr, yt.cr, 0.01),
            al=Chemistry._init_hyt_p(wt.al, yt.al, 0.01),
            nb=yt.nb * 100.0,
            v=yt.v * 100.0,
            ti=yt.ti * 100.0,
            n=yt.n * 100.0,
            b=yt.b * 100.0,
            s=yt.s * 100.0,
            p=yt.p * 100.0,
        )

    @staticmethod
    def yt_c_au(ch: Chem, wc: float) -> float:
        x0 = Chemistry.get_x0(ch)
        xc = wc / (MM.C * x0)
        return xc / (1.0 - xc)

    @staticmethod
    def yt_c_fe(ch: Chem, wc: float) -> float:
        x0 = Chemistry.get_x0(ch)
        xc = wc / (MM.C * x0)
        return (xc / 3.0) / (1.0 - xc)


@dataclass
class ExportData:
    wtIni: Chem = field(default_factory=Chem)
    wtCur: Chem = field(default_factory=Chem)
    tempPF: float = -1.0
    tempPE: float = -1.0
    tempB: float = -1.0
    tempM: float = -1.0
    tempF: float = -1.0
    vFR_PF: float = -1.0
    vFR_PE: float = -1.0
    vFR_B: float = -1.0
    vFR_GB: float = -1.0
    vFR_UB: float = -1.0
    vFR_AF: float = -1.0
    vFR_M: float = -1.0
    vFR_AU: float = -1.0
    d_alpha: float = -1.0
    d_bainite: float = -1.0
    tempInteg: list[float] = field(default_factory=lambda: [-1.0] * 6)
    cCem: float = -1.0
