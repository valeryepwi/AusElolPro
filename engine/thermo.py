"""Thermodynamic models: Critical temperatures (TempCrit) and CALPHAD Gibbs free energy (Energy)."""
import math
from functools import lru_cache
from .chemistry import Chem, Chemistry


class TempCrit:
    @staticmethod
    def temp_ap1(ch: Chem) -> float:
        return (
            726.5
            - 22.11 * ch.mn
            + 14.9 * ch.si
            - 8.13 * ch.cr
            - 15.88 * ch.ni
            + 3.11 * ch.mo
            - 1.97 * ch.mn * ch.si
            + 273.15
        )

    @staticmethod
    def temp_ap3(ch: Chem) -> float:
        if ch.mn < 2.0 and ch.si < 2.0 and ch.cr < 2.0 and ch.ni < 2.0 and ch.mo < 2.0:
            v0 = (
                946.79
                - 53.7 * ch.mn
                + 52.07 * ch.si
                + 14.24 * (ch.si ** 2)
                - 9.2 * ch.cr
                - 49.62 * ch.ni
                + 27.05 * ch.mo
                + 1.72 * (ch.mo ** 2)
                - 14.44 * ch.mn * ch.si
                - 4.91 * ch.mn * (ch.si ** 2)
            )
            v2 = (
                252.39
                - 28.8 * ch.mn
                + 36.72 * ch.si
                + 18.3 * (ch.si ** 2)
                - 28.31 * ch.ni
                + 19.69 * ch.mo
                + 2.21 * (ch.mo ** 2)
                - 8.39 * ch.mn * ch.si
                - 5.76 * ch.mn * (ch.si ** 2)
            )
            return v0 - v2 * (ch.c ** 0.5) + 273.15
        elif ch.c < 0.6:
            v0 = (
                928.1
                - 56.75 * ch.mn
                + 2.14 * (ch.mn ** 2)
                + 55.74 * ch.si
                + 15.51 * (ch.si ** 2)
                - 14.17 * ch.cr
                + 0.68 * (ch.cr ** 2)
                - 53.3 * ch.ni
                + 2.59 * (ch.ni ** 2)
                + 32.16 * ch.mo
                + 4.25 * (ch.mo ** 2)
                - 20.26 * ch.mn * ch.si
                - 0.84 * ch.mn * (ch.si ** 2)
                - 6.05 * ch.ni * ch.mo
                - 1.26 * ch.ni * (ch.mo ** 2)
            )
            v2 = (
                -232.6
                + 35.98 * ch.mn
                - 2.14 * (ch.mn ** 2)
                - 79.93 * ch.si
                - 11.78 * (ch.si ** 2)
                + 5.42 * ch.cr
                + 41.27 * ch.ni
                - 2.94 * (ch.ni ** 2)
                - 37.77 * ch.mo
                - 5.52 * (ch.mo ** 2)
                + 27.53 * ch.mn * ch.si
                - 1.3 * ch.mn * (ch.si ** 2)
                + 7.75 * ch.ni * ch.mo
                + 1.67 * ch.ni * (ch.mo ** 2)
            )
            return v0 + v2 * (ch.c ** 0.5614) + 273.15
        else:
            v0 = (
                928.1
                - 35.99 * ch.mn
                + 1.45 * ch.si
                + 10.26 * (ch.si ** 2)
                - 10.79 * ch.cr
                - 33.17 * ch.ni
                + 1.2 * (ch.ni ** 2)
                + 7.54 * ch.mo
                + 1.08 * (ch.mo ** 2)
                - 1.29 * ch.mn * ch.si
                - 2.05 * ch.mn * (ch.si ** 2)
                - 1.04 * ch.ni * ch.mo
                - 0.2 * ch.ni * (ch.mo ** 2)
            )
            v2 = (
                -232.6
                + 13.8 * ch.mn
                - 0.74 * (ch.mn ** 2)
                + 3.17 * ch.si
                - 8.13 * (ch.si ** 2)
                + 4.44 * ch.cr
                + 15.14 * ch.ni
                - 1.2 * (ch.ni ** 2)
                - 0.93 * ch.mo
                - 1.35 * (ch.mo ** 2)
                - 2.44 * ch.mn * ch.si
                + 1.78 * ch.mn * (ch.si ** 2)
                - 0.015 * ch.ni * ch.mo
                + 0.26 * ch.ni * (ch.mo ** 2)
            )
            return v0 + v2 * (ch.c ** 0.5614) + 273.15

    @staticmethod
    def temp_ms(ch: Chem) -> float:
        return (
            565.0
            - 600.0 * (1.0 - math.exp(-0.96 * ch.c))
            - 18.0 * ch.ni
            - 13.0 * ch.si
            - 10.0 * ch.cr
            - 31.0 * ch.mn
            - 12.0 * ch.mo
            + 273.15
        )


class Energy:
    def __init__(self) -> None:
        self.I0 = [
            [0, 6], [0, 7],
            [1, 6], [1, 7],
            [2, 6], [2, 7],
            [3, 6], [3, 7],
            [4, 6], [4, 7],
            [5, 6], [5, 7],
        ]
        self.I1 = [
            [0, 1, 6], [0, 1, 7],
            [0, 2, 6], [0, 2, 7],
            [3, 0, 6], [3, 0, 7],
            [0, 4, 6], [0, 4, 7],
            [0, 5, 6], [0, 5, 7],
            [1, 2, 7], [1, 4, 7],
            [3, 2, 7], [3, 1, 7],
            [3, 4, 6], [3, 4, 7],
            [3, 5, 6], [3, 5, 7],
            [5, 4, 7],
            [6, 7, 0], [6, 7, 1], [6, 7, 3], [6, 7, 4], [6, 7, 5],
        ]
        self.a = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 3.0, 3.0]

    @staticmethod
    def delta(i: int, j: int) -> float:
        return 1.0 if i == j else 0.0

    def eGHSerCC(self, T: float) -> float:
        return (
            -17368.441 + 170.73 * T - 24.3 * math.log(T) * T
            - 0.0004723 * T * T + 2562600.0 / T
            - 264300000.0 / (T * T) + 1.2e10 / (T ** 3)
        )

    def eGHSerCr(self, T: float) -> float:
        return (
            -8856.94 + 157.48 * T - 26.908 * T * math.log(T)
            + 0.00189435 * T * T - 1.47721e-6 * (T ** 3) + 139250.0 / T
        )

    def eGHSerFe(self, T: float) -> float:
        return (
            1225.7 + 124.134 * T - 23.5143 * T * math.log(T)
            - 0.00439752 * T * T - 5.89269e-8 * (T ** 3) + 77358.5 / T
        )

    def eGHSerMn(self, T: float) -> float:
        return (
            -8115.28 + 130.059 * T - 23.4582 * T * math.log(T)
            - 0.00734768 * T * T + 69827.0 / T
        )

    def eGHSerMo(self, T: float) -> float:
        return (
            -7746.302 + 131.9197 * T - 23.56414 * T * math.log(T)
            - 0.003443396 * T * T + 5.66283e-7 * (T ** 3)
            + 65812.0 / T - 1.30927e-10 * (T ** 4)
        )

    def eGHSerNi(self, T: float) -> float:
        return -5179.159 + 117.854 * T - 22.096 * T * math.log(T) - 0.0048407 * T * T

    def eGHSerSi(self, T: float) -> float:
        return (
            -8162.609 + 137.227259 * T - 22.8317533 * T * math.log(T)
            - 0.001912904 * T * T - 3.552e-9 * (T ** 3) + 176667.0 / T
        )

    def eGFeFCC(self, T: float) -> float:
        return -1462.4 + 8.282 * T - 1.15 * T * math.log(T) + 0.00064 * T * T + self.eGHSerFe(T)

    def eGMnBCC(self, T: float) -> float:
        return -3235.3 + 127.85 * T - 23.7 * T * math.log(T) - 0.00744271 * T * T + 60000.0 / T

    def eGMnFCC(self, T: float) -> float:
        return -3439.3 + 131.884 * T - 24.5177 * T * math.log(T) - 0.006 * T * T + 69600.0 / T

    def eGCrFCC(self, T: float) -> float:
        return 7284.0 + 0.163 * T + self.eGHSerCr(T)

    def eGNiBCC(self, T: float) -> float:
        return 8715.084 - 3.556 * T + self.eGHSerNi(T)

    def eGSiBCC(self, T: float) -> float:
        return 47000.0 - 22.5 * T + self.eGHSerSi(T)

    def eGFeCem(self, T: float) -> float:
        return -10745.0 + 706.04 * T - 120.6 * math.log(T) * T

    def eGMnCem(self, T: float) -> float:
        return -40379.0 + 3.524 * T + 3.0 * self.eGHSerMn(T) + self.eGHSerCC(T)

    def eGCrCem(self, T: float) -> float:
        return 3.0 * self.eGHSerCr(T) + self.eGHSerCC(T) - 48000.0 - 9.2888 * T

    def eGNiCem(self, T: float) -> float:
        return 3.0 * self.eGHSerNi(T) + self.eGHSerCC(T) + 34700.0 - 20.0 * T

    def eGMoCem(self, T: float) -> float:
        return 3.0 * self.eGHSerMo(T) + self.eGHSerCC(T) + 77000.0 - 57.4 * T

    def eGSiCem(self, T: float) -> float:
        return 250000.0 + 3.0 * self.eGHSerSi(T) + self.eGHSerCC(T)

    def eLCemFe_Cr(self, T: float) -> float:
        return 25278.0 - 17.5 * T

    def eLCemFe_Mn(self, T: float) -> float:
        return 10434.0 - 14.281 * T

    def eLL_alpha1(self, T: float) -> float:
        return -162500.0 + 40.0 * T

    def eLL_alpha2(self, T: float) -> float:
        return -2673.0 + 2.0415 * T

    def eLL_alpha3(self) -> float:
        return -35743.0

    def eLL_gamma1(self, T: float) -> float:
        return -331276.8 + 150.8 * T

    def eLL_gamma2(self, T: float) -> float:
        return 16580.0 - 9.783 * T

    def eLL_gamma3(self) -> float:
        return -30000.0

    def eG0_alpha(self, T: float, idx: int) -> float:
        if idx == 0:
            return 75.677 * T + 322050.0 + self.eGHSerFe(T) + 3.0 * self.eGHSerCC(T)
        if idx == 1:
            return self.eGHSerFe(T)
        if idx == 2:
            return 10000.0 + 30.0 * T + self.eGHSerMn(T) + 3.0 * self.eGHSerCC(T)
        if idx == 3:
            return self.eGMnBCC(T)
        if idx == 4:
            return 322050.0 - 75.677 * T + self.eGSiBCC(T) + 3.0 * self.eGHSerCC(T)
        if idx == 5:
            return self.eGSiBCC(T)
        if idx == 6:
            return self.eGHSerCr(T) + 3.0 * self.eGHSerCC(T) + 416000.0
        if idx == 7:
            return self.eGHSerCr(T)
        if idx == 8:
            return 400000.0 - 100.0 * T + self.eGHSerNi(T) + 3.0 * self.eGHSerCC(T)
        if idx == 9:
            return self.eGNiBCC(T)
        if idx == 10:
            return 331000.0 - 75.0 * T + self.eGHSerMo(T) + 3.0 * self.eGHSerCC(T)
        return self.eGHSerMo(T)

    def eG0_gamma(self, T: float, idx: int) -> float:
        if idx == 0:
            return 77207.0 - 15.877 * T + self.eGFeFCC(T) + self.eGHSerCC(T)
        if idx == 1:
            return self.eGFeFCC(T)
        if idx == 2:
            return 502.0 + 15.261 * T + self.eGHSerMn(T) + self.eGHSerCC(T)
        if idx == 3:
            return self.eGMnFCC(T)
        if idx == 4:
            return self.eGHSerSi(T) + self.eGHSerCC(T) - 20510.0 + 38.7 * T
        if idx == 5:
            return 51000.0 - 21.8 * T + self.eGHSerSi(T)
        if idx == 6:
            return self.eGHSerCr(T) + self.eGHSerCC(T) + 1200.0 - 1.94 * T
        if idx == 7:
            return self.eGCrFCC(T)
        if idx == 8:
            return self.eGHSerNi(T) + self.eGHSerCC(T) + 62000.0 - 7.6 * T
        if idx == 9:
            return self.eGHSerNi(T)
        if idx == 10:
            return -7500.0 - 8.3 * T - 750000.0 / T + self.eGHSerMo(T) + self.eGHSerCC(T)
        if idx == 11:
            return 15200.0 + 0.63 * T + self.eGHSerMo(T)
        return 0.0

    def eL_alpha(self, T: float, i1: int, i2: int) -> float:
        if i1 == 0:
            return (34052.0 - 23.467 * T) if i2 == 0 else 0.0
        if i1 == 1:
            return (-2759.0 + 1.237 * T) if i2 == 0 else 0.0
        if i1 == 2:
            return 78866.0 if i2 == 0 else 0.0
        if i1 == 3:
            if i2 == 0:
                return 4.0 * (-27809.0 + 11.62 * T - 10475.64)
            if i2 == 1:
                return -92352.0
            if i2 == 2:
                return 62240.0
            return 0.0
        if i1 == 4:
            return (-1250000.0 + 667.7 * T) if i2 == 0 else 0.0
        if i1 == 5:
            return (20500.0 - 9.68 * T) if i2 == 0 else 0.0
        if i1 == 6:
            if i2 == 0:
                return -190.0 - 1.28726 * T
            if i2 == 1:
                return 1789.03 - 1.92912 * T
            return 0.0
        if i1 == 7:
            if i2 == 0:
                return -190.0 - 1.28726 * T
            if i2 == 1:
                return 1789.03 - 1.92912 * T
            return 0.0
        if i1 == 8:
            return (-1750000.0 + 940.0 * T) if i2 == 0 else 0.0
        if i1 == 9:
            if i2 == 0:
                return 36818.0 - 9.141 * T
            if i2 == 1:
                return -362.0 - 5.724 * T
            return 0.0
        if i1 == 10:
            if i2 == 0:
                return -89620.7 + 2.94097 * T
            if i2 == 1:
                return -7500.0
            return 0.0
        if i1 == 11:
            if i2 == 0:
                return -51638.31 + 3.64 * T
            if i2 == 1:
                return 6276.0
            return 0.0
        if i1 == 12:
            if i2 == 0:
                return -102850.19 + 9.85457 * T
            if i2 == 1:
                return -49502.35 + 13.76967 * T
            return 0.0
        if i1 == 13:
            return (-8786.0 + 10.46 * T) if i2 == 0 else 0.0
        if i1 == 15:
            if i2 == 0:
                return 17170.0 - 11.8199 * T
            if i2 == 1:
                return 34418.0 - 11.8577 * T
            return 0.0
        if i1 == 17:
            if i2 == 0:
                return 28890.0 - 7.962 * T
            if i2 == 1:
                return 5974.0 - 2.428 * T
            return 0.0
        if i1 == 18:
            return 46422.0 if i2 == 0 else 0.0
        if i1 == 19:
            return -956.63 * T if i2 == 0 else 0.0
        if i1 == 21:
            return -190.0 * T if i2 == 0 else 0.0
        return 0.0

    def eL_gamma(self, T: float, i1: int, i2: int) -> float:
        if i1 == 0:
            return (34052.0 - 23.467 * T) if i2 == 0 else 0.0
        if i1 == 1:
            if i2 == 0:
                return -7762.0 + 3.865 * T
            if i2 == 1:
                return -259.0
            return 0.0
        if i1 == 2:
            if i2 == 0:
                return 143220.0 + 39.31 * T
            if i2 == 1:
                return -216321.0
            return 0.0
        if i1 == 3:
            if i2 == 0:
                return -125248.0 + 41.116 * T
            if i2 == 1:
                return -142708.0
            if i2 == 2:
                return 89907.0
            return 0.0
        if i1 == 4:
            return (-74319.0 + 3.2352 * T) if i2 == 0 else 0.0
        if i1 == 5:
            if i2 == 0:
                return 10833.0 - 7.477 * T
            if i2 == 1:
                return 1410.0
            return 0.0
        if i1 == 6:
            if i2 == 0:
                return 49074.0 - 7.32 * T
            if i2 == 1:
                return -25800.0
            return 0.0
        if i1 == 7:
            if i2 == 0:
                return -12054.355 + 3.27413 * T
            if i2 == 1:
                return 11082.1315 - 4.45077 * T
            if i2 == 2:
                return -725.805174
            return 0.0
        if i1 == 8:
            return 6000.0 if i2 == 0 else 0.0
        if i1 == 9:
            return (28347.0 - 17.691 * T) if i2 == 0 else 0.0
        if i1 == 10:
            if i2 == 0:
                return -95600.0 + 2.94097 * T
            if i2 == 1:
                return -7500.0
            return 0.0
        if i1 == 11:
            if i2 == 0:
                return -58158.0 + 10.878 * T
            if i2 == 1:
                return 6276.0
            return 0.0
        if i1 == 12:
            if i2 == 0:
                return -122850.0 + 9.85457 * T
            if i2 == 1:
                return -49502.0 + 13.76967 * T
            return 0.0
        if i1 == 13:
            return (-13227.5 + 10.46 * T) if i2 == 0 else 0.0
        if i1 == 14:
            return (-125935.0 + 95.0 * T) if i2 == 0 else 0.0
        if i1 == 15:
            if i2 == 0:
                return 8030.0 - 12.8801 * T
            if i2 == 1:
                return 33080.0 - 16.0362 * T
            return 0.0
        if i1 == 16:
            return (-10240.0 + 17.65 * T) if i2 == 0 else 0.0
        if i1 == 17:
            if i2 == 0:
                return 28890.0 - 7.962 * T
            if i2 == 1:
                return 5974.0 - 2.428 * T
            return 0.0
        if i1 == 18:
            if i2 == 0:
                return 4803.7 - 5.96 * T
            if i2 == 1:
                return 10880.0
            return 0.0
        if i1 == 19:
            return -34671.0 if i2 == 0 else 0.0
        if i1 == 20:
            return -43433.0 if i2 == 0 else 0.0
        if i1 == 21:
            return (-11977.0 + 6.8194 * T) if i2 == 0 else 0.0
        if i1 == 22:
            return (-14902.0 + 7.5 * T) if i2 == 0 else 0.0
        if i1 == 23:
            return -41300.0 if i2 == 0 else 0.0
        return 0.0

    def b_alpha(self, y: list[float]) -> float:
        return (
            2.22 * y[0]
            - 0.27 * y[1] * y[7]
            + y[4] * 0.85
            - 0.01 * y[3] * y[7]
            - 0.008 * y[3] * y[6]
            - y[3] * 0.85 * y[0]
            + 4.0 * y[3] * y[4]
        )

    def fdf(self, tau: float) -> float:
        if tau > 1.0:
            return (
                0.320865604 * (tau ** -6.0)
                + 0.03055862895 * (tau ** -16.0)
                + 0.01069552 * (tau ** -26.0)
            )
        if tau > 0.0:
            return (
                0.905299383 * (tau ** -2.0)
                - 0.459025038 * tau * tau
                - 0.06120333855 * (tau ** 8.0)
                - 0.0229512519 * (tau ** 14.0)
            )
        return 0.0

    def ff(self, tau: float) -> float:
        if tau > 1.0:
            return (
                -0.0641731208 * (tau ** -5.0)
                - 0.00203724193 * (tau ** -15.0)
                - 0.0004278208 * (tau ** -25.0)
            )
        if tau > 0.0:
            return (
                1.0
                - 0.905299383 / tau
                - 0.153008346 * (tau ** 3.0)
                - 0.00680037095 * (tau ** 9.0)
                - 0.00153008346 * (tau ** 15.0)
            )
        return 0.0

    def tempC_alpha(self, y: list[float]) -> float:
        v0 = (
            -311.5 * y[3]
            + 1043.0 * y[0]
            + 575.0 * y[4]
            - 580.0 * y[1] * y[7]
            + y[3] * y[0] * (1650.0 + 550.0 * (y[3] - y[0]))
            + y[3] * y[4] * (2373.0 + 617.0 * (y[3] - y[4]))
            + 123.0 * y[0] * y[1] * y[7]
            + 504.0 * y[0] * y[2] * y[7] * (y[0] - y[2])
            + y[0] * y[5] * (335.0 + 526.0 * (y[0] - y[5]))
        )
        return -v0 / 3.0 if v0 < 0.0 else v0

    def tempC_gamma(self, y: list[float]) -> float:
        v0 = (
            -201.0 * y[0]
            + 633.0 * y[4]
            - 1109.0 * y[3] * y[7]
            - 1620.0 * y[1] * y[7]
            - 3605.0 * y[3] * y[4]
            + y[0] * y[1] * y[7] * (-2282.0 - 2068.0 * (y[0] - y[1]))
            + y[0] * y[4] * y[7] * (2133.0 - 682.0 * (y[0] - y[4]))
        )
        if v0 <= 0.0:
            return -v0
        return v0

    def dGmg_alpha(self, T: float, y: list[float], idx: int) -> float:
        tc = self.tempC_alpha(y)
        if tc == 0.0:
            return 0.0
        b = self.b_alpha(y)
        d = self.delta
        v6 = (
            2.22 * d(idx, 0)
            - 0.27 * (d(idx, 1) * y[7] + y[1] * d(idx, 7))
            + 0.85 * d(idx, 4)
            - 0.01 * (d(idx, 3) * y[7] + y[3] * d(idx, 7))
            - 0.008 * (d(idx, 3) * y[6] + y[3] * d(idx, 6))
            - 0.85 * (d(idx, 3) * y[0] + y[3] * d(idx, 0))
            + 4.0 * (d(idx, 3) * y[4] + y[3] * d(idx, 4))
        ) / (b + 1.0)
        v8 = math.log(b + 1.0) * self.fdf(T / tc) * T
        v14_1 = d(idx, 0) * y[1] * y[7] + y[0] * d(idx, 1) * y[7]
        v10 = (
            1043.0 * d(idx, 0)
            - 311.5 * d(idx, 3)
            + 575.0 * d(idx, 4)
            - 580.0 * (y[1] * d(idx, 7) + d(idx, 1) * y[7])
            + 123.0 * (v14_1 + y[0] * y[1] * d(idx, 7))
        )
        v12 = (d(idx, 3) * y[0] + y[3] * d(idx, 0)) * (1650.0 + 550.0 * (y[3] - y[0]))
        v10 = v10 + v12 + y[3] * y[0] * 550.0 * (d(idx, 3) - d(idx, 0))
        v12 = (d(idx, 3) * y[4] + y[3] * d(idx, 4)) * (2373.0 + 617.0 * (y[3] - y[4]))
        v10 = v10 + v12 + y[3] * y[4] * 617.0 * (d(idx, 3) - d(idx, 4))
        v14_2 = d(idx, 0) * y[2] * y[7] + y[0] * d(idx, 2) * y[7]
        v14_2 = (v14_2 + y[0] * y[2] * d(idx, 7)) * (y[0] - y[2]) + y[0] * y[2] * y[7] * (d(idx, 0) - d(idx, 2))
        v12 = (d(idx, 0) * y[5] + y[0] * d(idx, 5)) * (335.0 + 526.0 * (y[0] - y[5]))
        v10 = v10 + 504.0 * v14_2 + v12 + y[0] * y[5] * 526.0 * (d(idx, 0) - d(idx, 5))
        return v6 * self.ff(T / tc) - (v8 / (tc * tc)) * v10

    def dGE_alpha(self, T: float, y: list[float], idx: int) -> float:
        d = self.delta
        v6 = 0.0
        if idx in (0, 1, 2, 7):
            v6 = (y[0] * y[1] * y[2] * y[7] / y[idx]) * self.eLL_alpha1(T)
        v8 = 0.0
        if idx in (0, 3, 4, 7):
            v8 = (y[3] * y[0] * y[4] * y[7] / y[idx]) * self.eLL_alpha2(T)
        v10 = 0.0
        if idx in (3, 4, 5, 7):
            v10 = (y[0] * y[5] * y[4] * y[7] / y[idx]) * self.eLL_alpha3()
        v12 = 0.0
        for j in range(24):
            i0, i1, i2 = self.I1[j]
            v14 = 0.0
            v16 = 0.0
            for k in range(3):
                L = self.eL_alpha(T, j, k)
                v14 += L * ((y[i0] - y[i1]) ** k)
                if k > 0:
                    v16 += k * L * ((y[i0] - y[i1]) ** (k - 1))
            prod = y[i0] * y[i1] * y[i2]
            c1 = (d(idx, i0) + d(idx, i1) + d(idx, i2)) / y[idx]
            v12 += prod * (c1 * v14 + (d(idx, i0) - d(idx, i1)) * v16)
        return v12 + v6 + v8 + v10

    def dGE_gamma(self, T: float, y: list[float], idx: int) -> float:
        d = self.delta
        v6 = 0.0
        if idx in (0, 1, 2, 7):
            v6 = (y[0] * y[1] * y[2] * y[7] / y[idx]) * self.eLL_gamma1(T)
        v8 = 0.0
        if idx in (0, 3, 4, 7):
            v8 = (y[3] * y[0] * y[4] * y[7] / y[idx]) * self.eLL_gamma2(T)
        v10 = 0.0
        if idx in (3, 4, 5, 7):
            v10 = (y[3] * y[5] * y[4] * y[7] / y[idx]) * self.eLL_gamma3()
        v12 = 0.0
        if idx in (0, 4, 5, 7):
            v28 = -204791.0 + 163.93 * T + (11555.0 - 55.81 * T) * (y[0] - y[5]) + 77975.0 * ((y[0] - y[5]) ** 2)
            v12 = (y[0] * y[5] * y[4] * y[7] / y[idx]) * v28
        v14 = 0.0
        if idx == 0:
            v14 = y[0] * y[5] * y[4] * y[7] * (11555.0 - 55.81 * T + 155950.0 * y[0] - 155950.0 * y[5])
        v16 = 0.0
        if idx == 5:
            v16 = y[0] * y[5] * y[4] * y[7] * (-11555.0 + 55.81 * T - 155950.0 * y[0] + 155950.0 * y[5])
        v18 = 0.0
        for j in range(24):
            i0, i1, i2 = self.I1[j]
            v20 = 0.0
            v22 = 0.0
            for k in range(3):
                L = self.eL_gamma(T, j, k)
                v20 += L * ((y[i0] - y[i1]) ** k)
                if k > 0:
                    v22 += k * L * ((y[i0] - y[i1]) ** (k - 1))
            prod = y[i0] * y[i1] * y[i2]
            c1 = (d(idx, i0) + d(idx, i1) + d(idx, i2)) / y[idx]
            v18 += prod * (c1 * v20 + (d(idx, i0) - d(idx, i1)) * v22)
        return v18 + v6 + v8 + v10 + v12 + v14 + v16

    def dG_alpha(self, T: float, y: list[float], idx: int) -> float:
        d = self.delta
        v6 = 0.0
        for j in range(12):
            i0, i1 = self.I0[j]
            v6 += (d(idx, i0) * y[i1] + d(idx, i1) * y[i0]) * self.eG0_alpha(T, j)
        v4 = (math.log(y[idx]) + 1.0) if y[idx] > 0.0 else 0.0
        return 8.314 * T * self.a[idx] * v4 + v6 + self.dGE_alpha(T, y, idx) + self.dGmg_alpha(T, y, idx)

    def dG_gamma(self, T: float, y: list[float], idx: int) -> float:
        d = self.delta
        v0 = 0.0
        for j in range(12):
            i0, i1 = self.I0[j]
            v0 += (d(idx, i0) * y[i1] + d(idx, i1) * y[i0]) * self.eG0_gamma(T, j)
        return 8.314 * T * (math.log(y[idx]) + 1.0) + v0 + self.dGE_gamma(T, y, idx)

    def eG_alpha(self, T: float, y: list[float]) -> float:
        v10 = sum(y[i0] * y[i1] * self.eG0_alpha(T, j) for j, (i0, i1) in enumerate(self.I0))
        v12 = sum(
            8.314 * T * (self.a[k] * y[k] * math.log(y[k]) if y[k] > 0.0 else 0.0)
            for k in range(8)
        )
        v14 = 0.0
        for j in range(24):
            i0, i1, i2 = self.I1[j]
            v8 = sum(self.eL_alpha(T, j, k) * ((y[i0] - y[i1]) ** k) for k in range(3))
            v14 += y[i0] * y[i1] * y[i2] * v8
        v20 = (
            v10 + v12 + v14
            + self.eLL_alpha1(T) * y[0] * y[1] * y[2] * y[7]
            + self.eLL_alpha2(T) * y[3] * y[0] * y[4] * y[7]
            + self.eLL_alpha3() * y[0] * y[5] * y[4] * y[7]
        )
        v22 = 8.314 * T * math.log(self.b_alpha(y) + 1.0) * self.ff(T / self.tempC_alpha(y))
        return v20 + v22

    def eG_gamma(self, T: float, y: list[float]) -> float:
        v10 = sum(y[i0] * y[i1] * self.eG0_gamma(T, j) for j, (i0, i1) in enumerate(self.I0))
        v12 = sum(
            8.314 * T * (y[k] * math.log(y[k]) if y[k] > 0.0 else 0.0)
            for k in range(8)
        )
        v14 = 0.0
        for j in range(24):
            i0, i1, i2 = self.I1[j]
            v8 = sum(self.eL_gamma(T, j, k) * ((y[i0] - y[i1]) ** k) for k in range(3))
            v14 += y[i0] * y[i1] * y[i2] * v8
        v22 = (
            v10 + v12 + v14
            + self.eLL_gamma1(T) * y[0] * y[1] * y[2] * y[7]
            + self.eLL_gamma2(T) * y[3] * y[0] * y[4] * y[7]
            + self.eLL_gamma3() * y[3] * y[5] * y[4] * y[7]
        )
        v26 = -204791.0 + 163.93 * T + (11555.0 - 55.81 * T) * (y[0] - y[5]) + 77975.0 * ((y[0] - y[5]) ** 2)
        return v22 + y[0] * y[5] * y[4] * y[7] * v26

    def eG_Cem(self, T: float, y: list[float]) -> float:
        v2 = sum(
            24.942 * T * (y[k] * math.log(y[k]) if y[k] > 0.0 else 0.0)
            for k in range(6)
        )
        return (
            y[0] * self.eGFeCem(T)
            + y[1] * self.eGMnCem(T)
            + y[3] * self.eGCrCem(T)
            + y[4] * self.eGNiCem(T)
            + y[5] * self.eGMoCem(T)
            + y[2] * self.eGSiCem(T)
            + v2
            + y[0] * y[1] * self.eLCemFe_Mn(T)
            + y[0] * y[3] * self.eLCemFe_Cr(T)
            + y[0] * y[4] * 29400.0
            + y[0] * y[3] * y[4] * 60000.0
            + y[3] * y[4] * 27898.0
            + y[3] * y[5] * 60000.0
        )

    def eCP_alpha(self, T: float, y: list[float], idx: int) -> float:
        return self._eCP_alpha_cached(T, tuple(y), idx)

    @lru_cache(maxsize=8192)
    def _eCP_alpha_cached(self, T: float, y: tuple[float, ...], idx: int) -> float:
        mapping = {0: 1, 1: 3, 2: 5, 3: 7, 4: 9, 5: 11, 6: 0}
        v4 = mapping.get(idx, 0)
        if v4 == 0:
            return (self.dG_alpha(T, y, 6) - self.dG_alpha(T, y, 7)) / 3.0
        v6 = sum(self.dG_alpha(T, y, self.I0[v4][k]) for k in range(2))
        v8 = sum(self.dG_alpha(T, y, k) * y[k] for k in range(8))
        return self.eG_alpha(T, y) + v6 - v8

    def eCP_gamma(self, T: float, y: list[float], idx: int) -> float:
        return self._eCP_gamma_cached(T, tuple(y), idx)

    @lru_cache(maxsize=8192)
    def _eCP_gamma_cached(self, T: float, y: tuple[float, ...], idx: int) -> float:
        mapping = {0: 1, 1: 3, 2: 5, 3: 7, 4: 9, 5: 11, 6: 0}
        v4 = mapping.get(idx, 0)
        if v4 == 0:
            return self.dG_gamma(T, y, 6) - self.dG_gamma(T, y, 7)
        v6 = sum(self.dG_gamma(T, y, self.I0[v4][k]) for k in range(2))
        v8 = sum(self.dG_gamma(T, y, k) * y[k] for k in range(8))
        return self.eG_gamma(T, y) + v6 - v8
