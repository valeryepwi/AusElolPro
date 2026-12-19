"""Auto-transpiled AusEvol Pro core engine (CEquil, Phys, MechProp, AusEvol)."""
import math
from .constants import Const, CLB, MM
from .chemistry import Chem as _Chem, Chemistry as _Chemistry, ExportData as _ExportData
from .thermo import Energy, TempCrit as _TempCrit


class JavaList(list):
    def add(self, item):
        self.append(item)
        return True
    def get(self, idx):
        return self[idx]
    def set(self, idx, val):
        old = self[idx]
        self[idx] = val
        return old
    def remove(self, idx):
        if isinstance(idx, int):
            return self.pop(idx)
        super().remove(idx)
        return True
    def size(self):
        return len(self)


class Chem(_Chem):
    def _init_1(self, other):
        self.__init__(
            c=other.c, mn=other.mn, si=other.si, cu=other.cu, ni=other.ni,
            mo=other.mo, cr=other.cr, al=other.al, nb=other.nb, v=other.v,
            ti=other.ti, n=other.n, b=other.b, s=other.s, p=other.p,
        )
    def correctChem(self):
        self.correct_chem()


class Chemistry(_Chemistry):
    calcSiteFractions = staticmethod(_Chemistry.calc_site_fractions)
    calcSiteFractionsP = staticmethod(_Chemistry.calc_site_fractions_p)
    getX0 = staticmethod(_Chemistry.get_x0)
    inithYtP = staticmethod(_Chemistry._init_hyt_p)
    ytCAu = staticmethod(_Chemistry.yt_c_au)
    ytCFe = staticmethod(_Chemistry.yt_c_fe)


class TempCrit(_TempCrit):
    tempAp1 = staticmethod(_TempCrit.temp_ap1)
    tempAp3 = staticmethod(_TempCrit.temp_ap3)
    tempMs = staticmethod(_TempCrit.temp_ms)


class ExportData(_ExportData):
    def nullExportData(self):
        self.wtIni = Chem()
        self.wtCur = Chem()
        self.tempPF = -1.0
        self.tempPE = -1.0
        self.tempB = -1.0
        self.tempM = -1.0
        self.tempF = -1.0
        self.vFR_PF = -1.0
        self.vFR_PE = -1.0
        self.vFR_B = -1.0
        self.vFR_GB = -1.0
        self.vFR_UB = -1.0
        self.vFR_AF = -1.0
        self.vFR_M = -1.0
        self.vFR_AU = -1.0
        self.d_alpha = -1.0
        self.d_bainite = -1.0
        self.tempInteg = [-1.0] * 6
        self.cCem = -1.0

class AusEvol_1DVF:
    def _init_1(self, arg0):
        v0 = 0.0
        self.this_0 = arg0
        self.pf = v0
        self.pe = v0
        self.b = v0
        self.ba = v0
        self.m = v0
        self.sAu = v0
        self.sB = v0
        return

class AusEvol_1ParamDAU:
    def _init_2(self, arg0, arg1):
        self.this_0 = arg0
        self.d0 = arg1
        self.dDRex = arg1
        self.dSRex = arg1
        self.dIni = arg1
        self.dCur = arg1
        return

class AusEvol_1VFR:
    def _init_1(self, arg0):
        v2 = 1.0
        v0 = 0.0
        self.this_0 = arg0
        self.au = v2
        self.pf = v0
        self.pe = v0
        self.b = v0
        self.m = v0
        self.bu = v0
        self.bg = v0
        self.ba = v0
        self.srx = v2
        self.drx = v0
        self.aum = v0
        self.maxPF = v0
        return

class AusEvol:
    def __init__(self):
        v0 = 0
        v2 = 0.0
        self.wtIni = v0
        self.dAu = v2
        self.cR = v2
        self.timeTemp = v0
        v0 = ExportData.__new__(ExportData)
        v0.__init__()
        self.exportData = v0
        return
    def _init_4(self, arg0, arg1, arg2, arg3):
        v0 = Chem.__new__(Chem)
        v0._init_1(arg0)
        self.wtIni = v0
        self.dAu = arg1
        self.cR = arg2
        self.timeTemp = arg3
        v0 = ExportData.__new__(ExportData)
        v0.__init__()
        self.exportData = v0
        return
    def initTemp(self, arg0, arg1):
        pc = 0
        while True:
            if pc < 47:
                if pc == 0:
                    v0 = 0.0
                    v2 = 0
                    pc = 3; continue
                elif pc == 3:
                    v3 = len(arg0)
                    v3 = v3 + -2
                    if v2 > v3: pc = 89; continue
                    pc = 8; continue
                elif pc == 8:
                    v3 = arg0[v2]
                    v6 = 0
                    v6 = v3[v6]
                    v3 = (1 if v6 > arg1 else (-1 if v6 < arg1 else 0))
                    if v3 > 0: pc = 110; continue
                    pc = 17; continue
                elif pc == 17:
                    v3 = v2 + 1
                    v3 = arg0[v3]
                    v6 = 0
                    v6 = v3[v6]
                    v3 = (1 if arg1 > v6 else (-1 if arg1 < v6 else 0))
                    if v3 > 0: pc = 110; continue
                    pc = 28; continue
                elif pc == 28:
                    v3 = v2 + 1
                    v3 = arg0[v3]
                    v6 = 0
                    v6 = v3[v6]
                    v3 = arg0[v2]
                    v8 = 0
                    v8 = v3[v8]
                    v6 = v6 - v8
                    v8 = 0.0
                    v3 = (1 if v6 > v8 else (-1 if v6 < v8 else 0))
                    if v3 == 0: pc = 89; continue
                    pc = 47; continue
            else:
                if pc == 47:
                    v3 = arg0[v2]
                    v6 = 1
                    v6 = v3[v6]
                    v3 = arg0[v2]
                    v8 = 0
                    v8 = v3[v8]
                    v8 = arg1 - v8
                    v3 = v2 + 1
                    v3 = arg0[v3]
                    v10 = 1
                    v10 = v3[v10]
                    v3 = arg0[v2]
                    v12 = 1
                    v12 = v3[v12]
                    v10 = v10 - v12
                    v8 = v8 * v10
                    v3 = v2 + 1
                    v3 = arg0[v3]
                    v10 = 0
                    v10 = v3[v10]
                    v3 = arg0[v2]
                    v12 = 0
                    v12 = v3[v12]
                    v10 = v10 - v12
                    v8 = v8 / v10
                    v0 = v6 + v8
                    pc = 89; continue
                elif pc == 89:
                    v3 = len(arg0)
                    v3 = v3 + -1
                    v3 = arg0[v3]
                    v6 = 0
                    v4 = v3[v6]
                    v3 = (1 if arg1 > v4 else (-1 if arg1 < v4 else 0))
                    if v3 != 0: pc = 109; continue
                    pc = 101; continue
                elif pc == 101:
                    v3 = len(arg0)
                    v3 = v3 + -1
                    v3 = arg0[v3]
                    v6 = 1
                    v0 = v3[v6]
                    pc = 109; continue
                elif pc == 109:
                    return v0
                elif pc == 110:
                    v2 = v2 + 1
                    pc = 3; continue
    def timeStep(self):
        v0 = 0.5
        v2 = self.cR
        v0 = v0 / v2
        return v0
    def calcDAu(self, arg0, arg1, arg2):
        pc = 0
        while True:
            if pc == 0:
                v0 = self
                v14 = v0.wtIni
                v0 = self
                v15 = v0.wtIni
                _res = Chemistry.calcSiteFractions(v15)
                v15 = _res
                _res = Chemistry.calcSiteFractionsP(v14, v15)
                v11 = _res
                _res = Phys.energeyActivationSD(v11)
                v8 = _res
                v14 = 480.0
                v16 = 4.7000000000000004e-05
                v16 = v16 * v8
                _res = math.exp(v16)
                v16 = _res
                v14 = v14 * v16
                v16 = -0.59
                v16 = v16 * v8
                v18 = 8.314
                v16 = v16 / v18
                v16 = v16 / arg2
                _res = math.exp(v16)
                v16 = _res
                v4 = v14 * v16
                v14 = 350.0
                v16 = -1.0
                _res = (v14 ** v16)
                v2 = _res
                v6 = arg0
                v14 = 0.01
                v12 = arg1 / v14
                v10 = 1
                pc = 78; continue
            elif pc == 78:
                v14 = v10
                v14 = (1 if v14 > v12 else (-1 if v14 < v12 else 0))
                if v14 > 0: pc = 99; continue
                pc = 83; continue
            elif pc == 83:
                v14 = 1.0
                v14 = v14 / v6
                v14 = v14 - v2
                v14 = v14 * v4
                v16 = 0.01
                v14 = v14 * v16
                v6 = v6 + v14
                v10 = v10 + 1
                pc = 78; continue
            elif pc == 99:
                return v6
    def calcMicr(self):
        self.history = []
        pc = 0
        while True:
            if pc < 7377:
                if pc < 3543:
                    if pc < 1659:
                        if pc < 1502:
                            if pc < 1240:
                                if pc < 1183:
                                    if pc == 0:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5.nullExportData()
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v9 = 0
                                        v5 = v5[v9]
                                        v9 = 0
                                        v162 = v5[v9]
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v0 = self
                                        v1 = v162
                                        _res = v0.initTemp(v5, v1)
                                        v12 = _res
                                        v16 = 273.15
                                        v6 = v12 + v16
                                        v182 = Chem.__new__(Chem)
                                        v0 = self
                                        v5 = v0.wtIni
                                        v0 = v182
                                        v0._init_1(v5)
                                        v183 = Chem.__new__(Chem)
                                        v0 = self
                                        v5 = v0.wtIni
                                        v0 = v183
                                        v0._init_1(v5)
                                        _res = Chemistry.calcSiteFractions(v182)
                                        v32 = _res
                                        v0 = v32
                                        v12 = v0.ti
                                        v0 = v32
                                        v0 = v0.n
                                        v16 = v0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 3642; continue
                                        pc = 76; continue
                                    elif pc == 76:
                                        v0 = v32
                                        v12 = v0.ti
                                        v0 = v32
                                        v0 = v0.n
                                        v16 = v0
                                        v12 = v12 - v16
                                        v0 = v32
                                        v0.ti = v12
                                        v12 = 0.0
                                        v0 = v32
                                        v0.n = v12
                                        pc = 98; continue
                                    elif pc == 98:
                                        v0 = self
                                        v5 = v0.wtIni
                                        _res = Chemistry.getX0(v5)
                                        v184 = _res
                                        v0 = v32
                                        v12 = v0.ti
                                        v16 = 47.9
                                        v16 = v16 * v184
                                        v20 = 47.9
                                        v0 = self
                                        v5 = v0.wtIni
                                        v0 = v5.c
                                        v30 = v0
                                        v20 = v20 * v30
                                        v30 = 12.01
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v0 = v182
                                        v0.ti = v12
                                        v0 = v32
                                        v12 = v0.n
                                        v16 = 14.007
                                        v16 = v16 * v184
                                        v20 = 14.007
                                        v0 = self
                                        v5 = v0.wtIni
                                        v0 = v5.c
                                        v30 = v0
                                        v20 = v20 * v30
                                        v30 = 12.01
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v0 = v182
                                        v0.n = v12
                                        v0 = self
                                        v5 = v0.wtIni
                                        v0 = v182
                                        v12 = v0.ti
                                        v5.ti = v12
                                        v0 = self
                                        v5 = v0.wtIni
                                        v0 = v182
                                        v12 = v0.n
                                        v5.n = v12
                                        v0 = v182
                                        v1 = v32
                                        _res = Chemistry.calcSiteFractionsP(v0, v1)
                                        v19 = _res
                                        v190 = Chem.__new__(Chem)
                                        v0 = v190
                                        v1 = v19
                                        v0._init_1(v1)
                                        v5 = 3
                                        v0 = [0.0] * v5
                                        v23 = v0
                                        v23 = [0.0, 0.0, 0.0]
                                        v5 = 3
                                        v0 = [0.0] * v5
                                        v24 = v0
                                        v24 = [0.0, 0.0, 0.0]
                                        v5 = 3
                                        v0 = [0.0] * v5
                                        v149 = v0
                                        v149 = [0.0, 0.0, 0.0]
                                        v179 = AusEvol_1VFR.__new__(AusEvol_1VFR)
                                        v0 = v179
                                        v1 = self
                                        v0._init_1(v1)
                                        v86 = AusEvol_1ParamDAU.__new__(AusEvol_1ParamDAU)
                                        v0 = self
                                        v12 = v0.dAu
                                        v0 = v86
                                        v1 = self
                                        v0._init_2(v1, v12)
                                        v83 = AusEvol_1DVF.__new__(AusEvol_1DVF)
                                        v0 = v83
                                        v1 = self
                                        v0._init_1(v1)
                                        v156 = 0.0
                                        v158 = 0.0
                                        v150 = 0.0
                                        v5 = 5
                                        v0 = [0.0] * v5
                                        v87 = v0
                                        v87 = [0.0, 0.0, 0.0, 0.0, 0.0]
                                        v5 = 6
                                        v0 = [False] * v5
                                        v160 = v0
                                        v160 = [0, 0, 0, 0, 0, 0]
                                        v5 = 6
                                        v0 = [False] * v5
                                        v124 = v0
                                        v124 = [0, 0, 0, 0, 0, 0]
                                        v5 = 6
                                        v0 = [0.0] * v5
                                        v161 = v0
                                        v161 = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
                                        v80 = JavaList()
                                        v5 = 1
                                        v0 = v80
                                        v49 = JavaList()
                                        v5 = 1
                                        v0 = v49
                                        v81 = JavaList()
                                        v5 = 1
                                        v0 = v81
                                        v56 = JavaList()
                                        v5 = 1
                                        v0 = v56
                                        v58 = JavaList()
                                        v5 = 1
                                        v0 = v58
                                        v57 = JavaList()
                                        v5 = 1
                                        v0 = v57
                                        v59 = JavaList()
                                        v5 = 1
                                        v0 = v59
                                        v64 = JavaList()
                                        v5 = 1
                                        v0 = v64
                                        v65 = JavaList()
                                        v5 = 1
                                        v0 = v65
                                        v66 = JavaList()
                                        v5 = 1
                                        v0 = v66
                                        v67 = JavaList()
                                        v5 = 1
                                        v0 = v67
                                        v82 = JavaList()
                                        v5 = 1
                                        v0 = v82
                                        v68 = JavaList()
                                        v5 = 1
                                        v0 = v68
                                        v69 = JavaList()
                                        v5 = 1
                                        v0 = v69
                                        v70 = JavaList()
                                        v5 = 1
                                        v0 = v70
                                        v71 = JavaList()
                                        v5 = 1
                                        v0 = v71
                                        v72 = JavaList()
                                        v5 = 1
                                        v0 = v72
                                        v73 = JavaList()
                                        v5 = 1
                                        v0 = v73
                                        v74 = JavaList()
                                        v5 = 1
                                        v0 = v74
                                        v75 = JavaList()
                                        v5 = 1
                                        v0 = v75
                                        v76 = JavaList()
                                        v5 = 1
                                        v0 = v76
                                        v77 = JavaList()
                                        v5 = 1
                                        v0 = v77
                                        v78 = JavaList()
                                        v5 = 1
                                        v0 = v78
                                        v79 = JavaList()
                                        v5 = 1
                                        v0 = v79
                                        v4 = JavaList()
                                        v5 = 1
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v80
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v81
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v56
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v58
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v57
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v59
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v64
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v65
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v66
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v67
                                        _res = v0.add(v5)
                                        v0 = v32
                                        v12 = v0.c
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v82
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v68
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v69
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v70
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v71
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v72
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v73
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v74
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v75
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v76
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v77
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v78
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v79
                                        _res = v0.add(v5)
                                        v5 = 0
                                        _res = bool(v5)
                                        v5 = _res
                                        _res = v4.add(v5)
                                        v132 = 1
                                        v133 = 0
                                        v129 = 0
                                        v5 = 8
                                        v8 = [0.0] * v5
                                        v5 = 0
                                        v12 = 1.0
                                        v0 = v32
                                        v0 = v0.mn
                                        v16 = v0
                                        v0 = v32
                                        v0 = v0.si
                                        v20 = v0
                                        v16 = v16 + v20
                                        v0 = v32
                                        v0 = v0.cr
                                        v20 = v0
                                        v16 = v16 + v20
                                        v0 = v32
                                        v0 = v0.ni
                                        v20 = v0
                                        v16 = v16 + v20
                                        v0 = v32
                                        v0 = v0.cu
                                        v20 = v0
                                        v16 = v16 + v20
                                        v0 = v32
                                        v0 = v0.mo
                                        v20 = v0
                                        v16 = v16 + v20
                                        v12 = v12 - v16
                                        v8[v5] = v12
                                        v5 = 1
                                        v0 = v32
                                        v12 = v0.mn
                                        v8[v5] = v12
                                        v5 = 2
                                        v0 = v32
                                        v12 = v0.si
                                        v8[v5] = v12
                                        v5 = 3
                                        v0 = v32
                                        v12 = v0.cr
                                        v8[v5] = v12
                                        v5 = 4
                                        v0 = v32
                                        v12 = v0.ni
                                        v0 = v32
                                        v0 = v0.cu
                                        v16 = v0
                                        v12 = v12 + v16
                                        v8[v5] = v12
                                        v5 = 5
                                        v0 = v32
                                        v12 = v0.mo
                                        v8[v5] = v12
                                        v5 = 6
                                        v0 = v32
                                        v12 = v0.c
                                        v8[v5] = v12
                                        v5 = 7
                                        v12 = 1.0
                                        v0 = v32
                                        v0 = v0.c
                                        v16 = v0
                                        v12 = v12 - v16
                                        v8[v5] = v12
                                        v5 = 8
                                        v0 = [0.0] * v5
                                        v46 = v0
                                        v5 = 0
                                        v9 = 0
                                        v12 = v8[v9]
                                        v46[v5] = v12
                                        v5 = 1
                                        v9 = 1
                                        v12 = v8[v9]
                                        v46[v5] = v12
                                        v5 = 2
                                        v9 = 2
                                        v12 = v8[v9]
                                        v46[v5] = v12
                                        v5 = 3
                                        v9 = 3
                                        v12 = v8[v9]
                                        v46[v5] = v12
                                        v5 = 4
                                        v9 = 4
                                        v12 = v8[v9]
                                        v46[v5] = v12
                                        v5 = 5
                                        v9 = 5
                                        v12 = v8[v9]
                                        v46[v5] = v12
                                        v5 = 6
                                        v9 = 6
                                        v12 = v8[v9]
                                        v46[v5] = v12
                                        v5 = 7
                                        v9 = 7
                                        v12 = v8[v9]
                                        v46[v5] = v12
                                        v5 = 8
                                        v14 = [0.0] * v5
                                        v5 = 0
                                        v9 = 0
                                        v12 = v8[v9]
                                        v14[v5] = v12
                                        v5 = 1
                                        v9 = 1
                                        v12 = v8[v9]
                                        v14[v5] = v12
                                        v5 = 2
                                        v9 = 2
                                        v12 = v8[v9]
                                        v14[v5] = v12
                                        v5 = 3
                                        v9 = 3
                                        v12 = v8[v9]
                                        v14[v5] = v12
                                        v5 = 4
                                        v9 = 4
                                        v12 = v8[v9]
                                        v14[v5] = v12
                                        v5 = 5
                                        v9 = 5
                                        v12 = v8[v9]
                                        v14[v5] = v12
                                        v5 = 6
                                        v12 = 0.0
                                        v14[v5] = v12
                                        v5 = 7
                                        v12 = 1.0
                                        v14[v5] = v12
                                        v5 = 8
                                        v10 = [0.0] * v5
                                        v5 = 0
                                        v9 = 0
                                        v12 = v8[v9]
                                        v16 = 1.0
                                        v9 = 2
                                        v20 = v8[v9]
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v10[v5] = v12
                                        v5 = 1
                                        v9 = 1
                                        v12 = v8[v9]
                                        v16 = 1.0
                                        v9 = 2
                                        v20 = v8[v9]
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v10[v5] = v12
                                        v5 = 2
                                        v12 = 0.0
                                        v10[v5] = v12
                                        v5 = 3
                                        v9 = 3
                                        v12 = v8[v9]
                                        v16 = 1.0
                                        v9 = 2
                                        v20 = v8[v9]
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v10[v5] = v12
                                        v5 = 4
                                        v9 = 4
                                        v12 = v8[v9]
                                        v16 = 1.0
                                        v9 = 2
                                        v20 = v8[v9]
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v10[v5] = v12
                                        v5 = 5
                                        v9 = 5
                                        v12 = v8[v9]
                                        v16 = 1.0
                                        v9 = 2
                                        v20 = v8[v9]
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v10[v5] = v12
                                        v5 = 6
                                        v12 = 1.0
                                        v10[v5] = v12
                                        v5 = 7
                                        v12 = 0.0
                                        v10[v5] = v12
                                        v5 = 6
                                        v28 = v8[v5]
                                        v172 = 0.0
                                        v170 = 0.0
                                        _res = TempCrit.tempAp3(v182)
                                        v168 = _res
                                        v152 = 0.009
                                        v146 = 0
                                        v92 = 0.0
                                        v90 = 0.0
                                        v148 = 1
                                        v147 = 1
                                        v125 = 0
                                        v178 = 1
                                        pc = 1144; continue
                                    elif pc == 1144:
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v0 = self
                                        v9 = v0.timeTemp
                                        v9 = len(v9)
                                        v9 = v9 + -1
                                        v5 = v5[v9]
                                        v9 = 0
                                        v12 = v5[v9]
                                        v16 = 0.0001
                                        v12 = v12 - v16
                                        v5 = (1 if v162 > v12 else (-1 if v162 < v12 else 0))
                                        if v5 >= 0: pc = 11691; continue
                                        pc = 1171; continue
                                    elif pc == 1171:
                                        _res = self.timeStep()
                                        v116 = _res
                                        v0 = v179
                                        v12 = v0.au
                                        v5 = (1 if v12 > v152 else (-1 if v12 < v152 else 0))
                                        if v5 >= 0: pc = 1188; continue
                                        pc = 1183; continue
                                else:
                                    if pc == 1183:
                                        v116 = 0.1
                                        pc = 1188; continue
                                    elif pc == 1188:
                                        v12 = v162 + v116
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v0 = self
                                        v9 = v0.timeTemp
                                        v9 = len(v9)
                                        v9 = v9 + -1
                                        v5 = v5[v9]
                                        v9 = 0
                                        v16 = v5[v9]
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 1228; continue
                                        pc = 1210; continue
                                    elif pc == 1210:
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v0 = self
                                        v9 = v0.timeTemp
                                        v9 = len(v9)
                                        v9 = v9 + -1
                                        v5 = v5[v9]
                                        v9 = 0
                                        v12 = v5[v9]
                                        v116 = v12 - v162
                                        pc = 1228; continue
                                    elif pc == 1228:
                                        v0 = v179
                                        v12 = v0.au
                                        v5 = (1 if v12 > v152 else (-1 if v12 < v152 else 0))
                                        if v5 <= 0: pc = 11668; continue
                                        pc = 1236; continue
                                    elif pc == 1236:
                                        v5 = (1 if v6 > v168 else (-1 if v6 < v168 else 0))
                                        if v5 >= 0: pc = 11668; continue
                                        pc = 1240; continue
                            else:
                                if pc < 1298:
                                    if pc == 1240:
                                        v176 = 0.0
                                        _res = self.timeStep()
                                        v118 = _res
                                        v12 = v176 + v118
                                        v5 = (1 if v12 > v116 else (-1 if v12 < v116 else 0))
                                        if v5 <= 0: pc = 1254; continue
                                        pc = 1252; continue
                                    elif pc == 1252:
                                        v118 = v116 - v176
                                        pc = 1254; continue
                                    elif pc == 1254:
                                        v12 = v162 + v118
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v0 = self
                                        v9 = v0.timeTemp
                                        v9 = len(v9)
                                        v9 = v9 + -1
                                        v5 = v5[v9]
                                        v9 = 0
                                        v16 = v5[v9]
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 1294; continue
                                        pc = 1276; continue
                                    elif pc == 1276:
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v0 = self
                                        v9 = v0.timeTemp
                                        v9 = len(v9)
                                        v9 = v9 + -1
                                        v5 = v5[v9]
                                        v9 = 0
                                        v12 = v5[v9]
                                        v118 = v12 - v162
                                        pc = 1294; continue
                                    elif pc == 1294:
                                        v5 = (1 if v176 > v116 else (-1 if v176 < v116 else 0))
                                        if v5 >= 0: pc = 11668; continue
                                        pc = 1298; continue
                                else:
                                    if pc == 1298:
                                        v12 = 0.0
                                        v0 = v83
                                        v0.pf = v12
                                        v12 = 0.0
                                        v0 = v83
                                        v0.pe = v12
                                        v12 = 0.0
                                        v0 = v83
                                        v0.b = v12
                                        v12 = 0.0
                                        v0 = v83
                                        v0.ba = v12
                                        v12 = 0.0
                                        v0 = v83
                                        v0.m = v12
                                        v12 = 0.0
                                        v0 = v83
                                        v0.sAu = v12
                                        v12 = 0.0
                                        v0 = v83
                                        v0.sB = v12
                                        v5 = 6
                                        v0 = self
                                        v9 = v0.wtIni
                                        v0 = self
                                        v11 = v0.wtIni
                                        _res = CEquil.wcEquilFe_AuFe(v6, v11)
                                        v12 = _res
                                        _res = Chemistry.ytCFe(v9, v12)
                                        v12 = _res
                                        v14[v5] = v12
                                        v5 = 7
                                        v12 = 1.0
                                        v9 = 6
                                        v16 = v14[v9]
                                        v12 = v12 - v16
                                        v14[v5] = v12
                                        v0 = self
                                        v5 = v0.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        _res = CEquil.wcEquilAu_AuFe(v6, v9)
                                        v12 = _res
                                        _res = Chemistry.ytCAu(v5, v12)
                                        v26 = _res
                                        v12 = 1.0
                                        v0 = v32
                                        v0 = v0.c
                                        v16 = v0
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v20 = 6.679787671999999e-06
                                        v20 = v26 / v20
                                        v5 = 6
                                        v30 = v14[v5]
                                        v36 = 3.0
                                        v30 = v30 * v36
                                        v36 = 7.0449995044e-06
                                        v30 = v30 / v36
                                        v20 = v20 - v30
                                        v16 = v16 / v20
                                        v12 = v12 - v16
                                        v0 = v179
                                        v0.maxPF = v12
                                        v0 = v179
                                        v12 = v0.maxPF
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 1463; continue
                                        pc = 1457; continue
                                    elif pc == 1457:
                                        v12 = 0.0
                                        v0 = v179
                                        v0.maxPF = v12
                                        pc = 1463; continue
                                    elif pc == 1463:
                                        v0 = v179
                                        v12 = v0.maxPF
                                        v16 = 1.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 1479; continue
                                        pc = 1473; continue
                                    elif pc == 1473:
                                        v12 = 1.0
                                        v0 = v179
                                        v0.maxPF = v12
                                        pc = 1479; continue
                                    elif pc == 1479:
                                        v134 = 1.0
                                        v136 = 1.0
                                        v5 = 6
                                        v12 = v8[v5]
                                        v5 = 6
                                        v16 = v14[v5]
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 > 0: pc = 3666; continue
                                        pc = 1493; continue
                                    elif pc == 1493:
                                        v11 = 0
                                        v5 = 0
                                        v9 = v8
                                        _res = Phys.eDriveEnergy(v5, v6, v8, v9, v10)
                                        v12 = _res
                                        v87[v11] = v12
                                        pc = 1502; continue
                        else:
                            if pc < 1589:
                                if pc < 1558:
                                    if pc == 1502:
                                        v5 = 3
                                        v11 = 3
                                        v12 = v6
                                        v15 = v8
                                        v16 = v10
                                        _res = Phys.eDriveEnergy(v11, v12, v14, v15, v16)
                                        v12 = _res
                                        v87[v5] = v12
                                        v5 = 4
                                        v11 = 4
                                        v12 = v6
                                        v15 = v8
                                        v16 = v10
                                        _res = Phys.eDriveEnergy(v11, v12, v14, v15, v16)
                                        v12 = _res
                                        v87[v5] = v12
                                        v5 = 0
                                        v12 = v87[v5]
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 1544; continue
                                        pc = 1535; continue
                                    elif pc == 1535:
                                        v5 = 0
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 1544; continue
                                        pc = 1540; continue
                                    elif pc == 1540:
                                        v5 = 0
                                        v9 = 1
                                        v160[v5] = v9
                                        pc = 1544; continue
                                    elif pc == 1544:
                                        v5 = 0
                                        v12 = v87[v5]
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 < 0: pc = 1562; continue
                                        pc = 1553; continue
                                    elif pc == 1553:
                                        v5 = 0
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 1562; continue
                                        pc = 1558; continue
                                else:
                                    if pc == 1558:
                                        v5 = 0
                                        v9 = 0
                                        v160[v5] = v9
                                        pc = 1562; continue
                                    elif pc == 1562:
                                        v5 = 3
                                        v12 = v87[v5]
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 1580; continue
                                        pc = 1571; continue
                                    elif pc == 1571:
                                        v5 = 3
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 1580; continue
                                        pc = 1576; continue
                                    elif pc == 1576:
                                        v5 = 3
                                        v9 = 1
                                        v160[v5] = v9
                                        pc = 1580; continue
                                    elif pc == 1580:
                                        v5 = 3
                                        v12 = v87[v5]
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 < 0: pc = 1598; continue
                                        pc = 1589; continue
                            else:
                                if pc < 1621:
                                    if pc == 1589:
                                        v5 = 3
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 1598; continue
                                        pc = 1594; continue
                                    elif pc == 1594:
                                        v5 = 3
                                        v9 = 0
                                        v160[v5] = v9
                                        pc = 1598; continue
                                    elif pc == 1598:
                                        v5 = 4
                                        v12 = v87[v5]
                                        v16 = -330.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 1621; continue
                                        pc = 1610; continue
                                    elif pc == 1610:
                                        v5 = 4
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 1621; continue
                                        pc = 1615; continue
                                    elif pc == 1615:
                                        v5 = 4
                                        v9 = 1
                                        v160[v5] = v9
                                        v170 = v6
                                        pc = 1621; continue
                                else:
                                    if pc == 1621:
                                        v5 = 4
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 1650; continue
                                        pc = 1626; continue
                                    elif pc == 1626:
                                        v5 = 4
                                        v12 = v87[v5]
                                        v16 = -330.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 > 0: pc = 1646; continue
                                        pc = 1638; continue
                                    elif pc == 1638:
                                        v12 = v170 - v6
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 1650; continue
                                        pc = 1646; continue
                                    elif pc == 1646:
                                        v5 = 4
                                        v9 = 0
                                        v160[v5] = v9
                                        pc = 1650; continue
                                    elif pc == 1650:
                                        v5 = 5
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 1659; continue
                                        pc = 1655; continue
                                    elif pc == 1655:
                                        _res = TempCrit.tempMs(v182)
                                        v172 = _res
                                        pc = 1659; continue
                    else:
                        if pc < 2314:
                            if pc < 1953:
                                if pc < 1930:
                                    if pc == 1659:
                                        v5 = 5
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 3680; continue
                                        pc = 1664; continue
                                    elif pc == 1664:
                                        v5 = (1 if v6 > v172 else (-1 if v6 < v172 else 0))
                                        if v5 >= 0: pc = 3680; continue
                                        pc = 1668; continue
                                    elif pc == 1668:
                                        v0 = v179
                                        v12 = v0.au
                                        v0 = v179
                                        v0.aum = v12
                                        v5 = 5
                                        v9 = 1
                                        v160[v5] = v9
                                        v5 = 0
                                        v9 = 1
                                        v124[v5] = v9
                                        v5 = 3
                                        v9 = 1
                                        v124[v5] = v9
                                        v5 = 4
                                        v9 = 1
                                        v124[v5] = v9
                                        v5 = 0
                                        v9 = 1
                                        v124[v5] = v9
                                        pc = 1696; continue
                                    elif pc == 1696:
                                        v5 = 0
                                        v12 = 0.0
                                        v24[v5] = v12
                                        v5 = 1
                                        v12 = 0.0
                                        v24[v5] = v12
                                        v5 = 2
                                        v12 = 0.0
                                        v24[v5] = v12
                                        v5 = 0
                                        v12 = 0.085
                                        v9 = CLB.S_PF
                                        v11 = 0
                                        v9 = v9[v11]
                                        v11 = 0
                                        v16 = v9[v11]
                                        v9 = CLB.S_PF
                                        v11 = 0
                                        v9 = v9[v11]
                                        v11 = 1
                                        v20 = v9[v11]
                                        v0 = self
                                        v9 = v0.wtIni
                                        v0 = v9.c
                                        v30 = v0
                                        v9 = CLB.S_PF
                                        v11 = 0
                                        v9 = v9[v11]
                                        v11 = 2
                                        v36 = v9[v11]
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 100.0
                                        v0 = v182
                                        v0 = v0.b
                                        v30 = v0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v23[v5] = v12
                                        v5 = 1
                                        v12 = 0.085
                                        v9 = CLB.S_PF
                                        v11 = 1
                                        v9 = v9[v11]
                                        v11 = 0
                                        v16 = v9[v11]
                                        v9 = CLB.S_PF
                                        v11 = 1
                                        v9 = v9[v11]
                                        v11 = 1
                                        v20 = v9[v11]
                                        v0 = self
                                        v9 = v0.wtIni
                                        v0 = v9.c
                                        v30 = v0
                                        v9 = CLB.S_PF
                                        v11 = 1
                                        v9 = v9[v11]
                                        v11 = 2
                                        v36 = v9[v11]
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 135.0
                                        v0 = v182
                                        v0 = v0.b
                                        v30 = v0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v23[v5] = v12
                                        v5 = 2
                                        v12 = 0.085
                                        v9 = CLB.S_PF
                                        v11 = 2
                                        v9 = v9[v11]
                                        v11 = 0
                                        v16 = v9[v11]
                                        v9 = CLB.S_PF
                                        v11 = 2
                                        v9 = v9[v11]
                                        v11 = 1
                                        v20 = v9[v11]
                                        v0 = self
                                        v9 = v0.wtIni
                                        v0 = v9.c
                                        v30 = v0
                                        v9 = CLB.S_PF
                                        v11 = 2
                                        v9 = v9[v11]
                                        v11 = 2
                                        v36 = v9[v11]
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v23[v5] = v12
                                        v5 = 0
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 1951; continue
                                        pc = 1925; continue
                                    elif pc == 1925:
                                        v5 = 1
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 1951; continue
                                        pc = 1930; continue
                                else:
                                    if pc == 1930:
                                        v5 = 3
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 1945; continue
                                        pc = 1935; continue
                                    elif pc == 1935:
                                        v5 = 4
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 1945; continue
                                        pc = 1940; continue
                                    elif pc == 1940:
                                        v5 = 5
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 1951; continue
                                        pc = 1945; continue
                                    elif pc == 1945:
                                        v5 = 1
                                        v9 = 1
                                        v160[v5] = v9
                                        v132 = v132 + -1
                                        pc = 1951; continue
                                    elif pc == 1951:
                                        if v146 != 0: pc = 1971; continue
                                        pc = 1953; continue
                            else:
                                if pc < 1995:
                                    if pc == 1953:
                                        v0 = v182
                                        v12 = v0.c
                                        v0 = self
                                        v5 = v0.wtIni
                                        _res = CEquil.wcEquilFe_AuFe(v6, v5)
                                        v16 = _res
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 > 0: pc = 1971; continue
                                        pc = 1969; continue
                                    elif pc == 1969:
                                        v146 = 1
                                        pc = 1971; continue
                                    elif pc == 1971:
                                        v5 = 0
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 4791; continue
                                        pc = 1976; continue
                                    elif pc == 1976:
                                        v5 = 0
                                        v5 = v124[v5]
                                        if v5 != 0: pc = 4791; continue
                                        pc = 1981; continue
                                    elif pc == 1981:
                                        v0 = v179
                                        v12 = v0.pf
                                        v0 = v179
                                        v0 = v0.maxPF
                                        v16 = v0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 4791; continue
                                        pc = 1995; continue
                                else:
                                    if pc == 1995:
                                        v0 = v179
                                        v12 = v0.maxPF
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 < 0: pc = 4791; continue
                                        pc = 2005; continue
                                    elif pc == 2005:
                                        v5 = 1
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 8433; continue
                                        pc = 2010; continue
                                    elif pc == 2010:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v56
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v58
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v57
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v59
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v64
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v80
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v81
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v65
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v66
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v67
                                        _res = v0.add(v5)
                                        v5 = 0
                                        _res = bool(v5)
                                        v5 = _res
                                        _res = v4.add(v5)
                                        v12 = 0.99
                                        v5 = (1 if v156 > v12 else (-1 if v156 < v12 else 0))
                                        if v5 >= 0: pc = 3737; continue
                                        pc = 2148; continue
                                    elif pc == 2148:
                                        v12 = 40.0
                                        v0 = v86
                                        v0 = v0.dSRex
                                        v16 = v0
                                        v20 = 1e-06
                                        v16 = v16 * v20
                                        v20 = 3.0
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v0 = v179
                                        v0 = v0.srx
                                        v16 = v0
                                        v12 = v12 * v16
                                        v5 = (1 if v92 > v12 else (-1 if v92 < v12 else 0))
                                        if v5 >= 0: pc = 3707; continue
                                        pc = 2187; continue
                                    elif pc == 2187:
                                        v16 = 0
                                        v5 = 0
                                        v20 = v87[v5]
                                        v22 = 0
                                        v17 = v6
                                        _res = Phys.nuclFreque(v16, v17, v19, v20, v22, v23, v24)
                                        v12 = _res
                                        v16 = 40.0
                                        v0 = v86
                                        v0 = v0.dSRex
                                        v20 = v0
                                        v30 = 1e-06
                                        v20 = v20 * v30
                                        v30 = 3.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 / v20
                                        v0 = v179
                                        v0 = v0.srx
                                        v20 = v0
                                        v16 = v16 * v20
                                        v16 = v16 - v92
                                        v12 = v12 * v16
                                        v5 = CLB.N_SITES
                                        v9 = 0
                                        v16 = v5[v9]
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v0 = v179
                                        v0 = v0.srx
                                        v16 = v0
                                        v12 = v12 * v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v58
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        pc = 2271; continue
                                    elif pc == 2271:
                                        v12 = 40.0
                                        v0 = v86
                                        v0 = v0.d0
                                        v16 = v0
                                        v20 = 1e-06
                                        v16 = v16 * v20
                                        v20 = 3.0
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 1.0
                                        v0 = v179
                                        v0 = v0.srx
                                        v20 = v0
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v5 = (1 if v90 > v12 else (-1 if v90 < v12 else 0))
                                        if v5 >= 0: pc = 3722; continue
                                        pc = 2314; continue
                        else:
                            if pc < 2805:
                                if pc < 2557:
                                    if pc == 2314:
                                        v16 = 0
                                        v5 = 0
                                        v20 = v87[v5]
                                        v22 = 1
                                        v17 = v6
                                        _res = Phys.nuclFreque(v16, v17, v19, v20, v22, v23, v24)
                                        v12 = _res
                                        v16 = 40.0
                                        v0 = v86
                                        v0 = v0.d0
                                        v20 = v0
                                        v30 = 1e-06
                                        v20 = v20 * v30
                                        v30 = 3.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 / v20
                                        v20 = 1.0
                                        v0 = v179
                                        v0 = v0.srx
                                        v30 = v0
                                        v20 = v20 - v30
                                        v16 = v16 * v20
                                        v16 = v16 - v90
                                        v12 = v12 * v16
                                        v5 = CLB.N_SITES
                                        v9 = 0
                                        v16 = v5[v9]
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v0 = v179
                                        v0 = v0.srx
                                        v20 = v0
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v57
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        pc = 2406; continue
                                    elif pc == 2406:
                                        v0 = v58
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v57
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v56
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        v0 = v58
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v12 * v118
                                        v92 = v92 + v12
                                        v0 = v57
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v12 * v118
                                        v90 = v90 + v12
                                        pc = 2483; continue
                                    elif pc == 2483:
                                        v0 = v179
                                        v12 = v0.srx
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 3782; continue
                                        pc = 2493; continue
                                    elif pc == 2493:
                                        v0 = v58
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v12 * v118
                                        v16 = 40.0
                                        v0 = v86
                                        v0 = v0.dSRex
                                        v20 = v0
                                        v30 = 1e-06
                                        v20 = v20 * v30
                                        v30 = 3.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 / v20
                                        v0 = v179
                                        v0 = v0.srx
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 / v16
                                        v16 = 0.01
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 3778; continue
                                        pc = 2555; continue
                                    elif pc == 2555:
                                        v148 = 1
                                        pc = 2557; continue
                                else:
                                    if pc == 2557:
                                        v0 = v179
                                        v12 = v0.srx
                                        v16 = 1.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 3790; continue
                                        pc = 2567; continue
                                    elif pc == 2567:
                                        v0 = v57
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v12 * v118
                                        v16 = 40.0
                                        v0 = v86
                                        v0 = v0.d0
                                        v20 = v0
                                        v30 = 1e-06
                                        v20 = v20 * v30
                                        v30 = 3.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 / v20
                                        v20 = 1.0
                                        v0 = v179
                                        v0 = v0.srx
                                        v30 = v0
                                        v20 = v20 - v30
                                        v16 = v16 * v20
                                        v12 = v12 / v16
                                        v16 = 0.01
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 3786; continue
                                        pc = 2633; continue
                                    elif pc == 2633:
                                        v147 = 1
                                        pc = 2635; continue
                                    elif pc == 2635:
                                        v12 = 0.99
                                        v5 = (1 if v156 > v12 else (-1 if v156 < v12 else 0))
                                        if v5 >= 0: pc = 3794; continue
                                        pc = 2644; continue
                                    elif pc == 2644:
                                        v16 = 1
                                        v5 = 0
                                        v20 = v87[v5]
                                        v22 = 0
                                        v17 = v6
                                        _res = Phys.nuclFreque(v16, v17, v19, v20, v22, v23, v24)
                                        v12 = _res
                                        v5 = CLB.N_SITES
                                        v9 = 1
                                        v16 = v5[v9]
                                        v12 = v12 * v16
                                        v0 = v86
                                        v0 = v0.dSRex
                                        v16 = v0
                                        v20 = 1e-06
                                        v16 = v16 * v20
                                        v20 = 2.0
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 3.54e-10
                                        v12 = v12 / v16
                                        v16 = 1.0
                                        v16 = v16 - v156
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v0 = v179
                                        v0 = v0.srx
                                        v16 = v0
                                        v62 = v12 * v16
                                        v16 = 1
                                        v5 = 0
                                        v20 = v87[v5]
                                        v22 = 1
                                        v17 = v6
                                        _res = Phys.nuclFreque(v16, v17, v19, v20, v22, v23, v24)
                                        v12 = _res
                                        v5 = CLB.N_SITES
                                        v9 = 1
                                        v16 = v5[v9]
                                        v12 = v12 * v16
                                        v0 = v86
                                        v0 = v0.d0
                                        v16 = v0
                                        v20 = 1e-06
                                        v16 = v16 * v20
                                        v20 = 2.0
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 3.54e-10
                                        v12 = v12 / v16
                                        v16 = 1.0
                                        v16 = v16 - v156
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v0 = v179
                                        v0 = v0.srx
                                        v20 = v0
                                        v16 = v16 - v20
                                        v60 = v12 * v16
                                        v12 = v62 + v60
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v59
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        pc = 2805; continue
                            else:
                                if pc < 3340:
                                    if pc == 2805:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v64
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        v0 = v56
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v12 * v118
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v65
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        v0 = v59
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v12 * v118
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v66
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        v0 = v64
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v12 * v118
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v67
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        v9 = 0
                                        v5 = 0
                                        v12 = v149[v5]
                                        v0 = v65
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v149[v9] = v12
                                        v9 = 1
                                        v5 = 1
                                        v12 = v149[v5]
                                        v0 = v66
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v149[v9] = v12
                                        v9 = 2
                                        v5 = 2
                                        v12 = v149[v5]
                                        v0 = v67
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v149[v9] = v12
                                        v12 = -0.05
                                        v5 = 0
                                        v16 = v87[v5]
                                        v12 = v12 / v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v80
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        v5 = 6
                                        v12 = v8[v5]
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v81
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        v12 = -0.06013952369497234
                                        v12 = v12 / v6
                                        v16 = 40000.0
                                        v20 = 94000.0
                                        v0 = v19
                                        v0 = v0.mn
                                        v30 = v0
                                        v36 = 0.31
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 9000.0
                                        v0 = v19
                                        v0 = v0.si
                                        v30 = v0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 62000.0
                                        v0 = v19
                                        v0 = v0.mo
                                        v30 = v0
                                        v36 = 0.5
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 9000.0
                                        v0 = v19
                                        v0 = v0.ni
                                        v30 = v0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 9000.0
                                        v0 = v19
                                        v0 = v0.cu
                                        v30 = v0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 8000.0
                                        v0 = v19
                                        v0 = v0.cr
                                        v30 = v0
                                        v36 = 0.9
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 158000.0
                                        v0 = v19
                                        v0 = v0.nb
                                        v30 = v0
                                        v36 = 0.3
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 0.0
                                        v0 = v19
                                        v0 = v0.v
                                        v30 = v0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 82128.0
                                        v0 = v19
                                        v0 = v0.ti
                                        v30 = v0
                                        v36 = 0.401
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        _res = math.exp(v12)
                                        v174 = _res
                                        v128 = 1
                                        pc = 3266; continue
                                    elif pc == 3266:
                                        v0 = v128
                                        v1 = v132
                                        if v0 > v1: pc = 4523; continue
                                        pc = 3272; continue
                                    elif pc == 3272:
                                        v0 = v65
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v66
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v0 = v67
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 3638; continue
                                        pc = 3324; continue
                                    elif pc == 3324:
                                        if v146 != 0: pc = 3481; continue
                                        pc = 3326; continue
                                    elif pc == 3326:
                                        v0 = v128
                                        _res = v4.get(v0)
                                        v5 = _res
                                        _res = bool(v5)
                                        v5 = _res
                                        if v5 == 0: pc = 3824; continue
                                        pc = 3340; continue
                                else:
                                    if pc == 3340:
                                        v12 = 6.679787671999999e-06
                                        v12 = v26 / v12
                                        v5 = 6
                                        v16 = v14[v5]
                                        v20 = 3.0
                                        v16 = v16 * v20
                                        v20 = 7.0449995044e-06
                                        v16 = v16 / v20
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 3809; continue
                                        pc = 3365; continue
                                    elif pc == 3365:
                                        v12 = 6.679787671999999e-06
                                        v12 = v26 / v12
                                        v16 = 6.679787671999999e-06
                                        v16 = v28 / v16
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 3809; continue
                                        pc = 3383; continue
                                    elif pc == 3383:
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 3809; continue
                                        pc = 3403; continue
                                    elif pc == 3403:
                                        v25 = 0
                                        v30 = v6
                                        _res = Phys.diffCGrow(v25, v26, v28, v30, v32)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v16 = v26 / v16
                                        v20 = 6.679787671999999e-06
                                        v20 = v28 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v16 = 6.679787671999999e-06
                                        v16 = v26 / v16
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 3481; continue
                                    elif pc == 3481:
                                        if v146 == 0: pc = 3543; continue
                                        pc = 3483; continue
                                    elif pc == 3483:
                                        v12 = 12000.0
                                        v12 = v12 * v174
                                        v16 = 1e-06
                                        v12 = v12 * v16
                                        v16 = -16237.67139764253
                                        v16 = v16 / v6
                                        v20 = -39.4
                                        v20 = v20 * v28
                                        _res = math.exp(v20)
                                        v20 = _res
                                        v16 = v16 * v20
                                        _res = math.exp(v16)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v5 = 0
                                        v16 = v87[v5]
                                        _res = abs(v16)
                                        v16 = _res
                                        v12 = v12 * v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 3543; continue
                else:
                    if pc < 4796:
                        if pc < 4005:
                            if pc < 3737:
                                if pc < 3680:
                                    if pc == 3543:
                                        v0 = v65
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v66
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v0 = v67
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 3638; continue
                                        pc = 3595; continue
                                    elif pc == 3595:
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v12 = v12 + v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 3638; continue
                                    elif pc == 3638:
                                        v128 = v128 + 1
                                        pc = 3266; continue
                                    elif pc == 3642:
                                        v0 = v32
                                        v12 = v0.n
                                        v0 = v32
                                        v0 = v0.ti
                                        v16 = v0
                                        v12 = v12 - v16
                                        v0 = v32
                                        v0.n = v12
                                        v12 = 0.0
                                        v0 = v32
                                        v0.ti = v12
                                        pc = 98; continue
                                    elif pc == 3666:
                                        v5 = 0
                                        v11 = 0
                                        v12 = v6
                                        v15 = v8
                                        v16 = v10
                                        _res = Phys.eDriveEnergy(v11, v12, v14, v15, v16)
                                        v12 = _res
                                        v87[v5] = v12
                                        pc = 1502; continue
                                else:
                                    if pc == 3680:
                                        v5 = 5
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 1696; continue
                                        pc = 3685; continue
                                    elif pc == 3685:
                                        v5 = (1 if v6 > v172 else (-1 if v6 < v172 else 0))
                                        if v5 <= 0: pc = 1696; continue
                                        pc = 3689; continue
                                    elif pc == 3689:
                                        v5 = 5
                                        v9 = 0
                                        v160[v5] = v9
                                        v5 = 0
                                        v9 = 0
                                        v124[v5] = v9
                                        v5 = 3
                                        v9 = 0
                                        v124[v5] = v9
                                        v5 = 4
                                        v9 = 0
                                        v124[v5] = v9
                                        pc = 1696; continue
                                    elif pc == 3707:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v58
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        pc = 2271; continue
                                    elif pc == 3722:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v57
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        pc = 2406; continue
                            else:
                                if pc < 3794:
                                    if pc == 3737:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v56
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v58
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v57
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        pc = 2483; continue
                                    elif pc == 3778:
                                        v148 = 0
                                        pc = 2557; continue
                                    elif pc == 3782:
                                        v148 = 1
                                        pc = 2557; continue
                                    elif pc == 3786:
                                        v147 = 0
                                        pc = 2635; continue
                                    elif pc == 3790:
                                        v147 = 1
                                        pc = 2635; continue
                                else:
                                    if pc == 3794:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v59
                                        v1 = v132
                                        _res = v0.set(v1, v5)
                                        pc = 2805; continue
                                    elif pc == 3809:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 3481; continue
                                    elif pc == 3824:
                                        v186 = v26
                                        v188 = v28
                                        pc = 3828; continue
                                    elif pc == 3828:
                                        v12 = 0.5
                                        v16 = v186 + v188
                                        v34 = v12 * v16
                                        v33 = 0
                                        v36 = v28
                                        v38 = v6
                                        v40 = v32
                                        _res = Phys.diffCGrow(v33, v34, v36, v38, v40)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v16 = v34 / v16
                                        v20 = 6.679787671999999e-06
                                        v20 = v28 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v16 = 6.679787671999999e-06
                                        v16 = v34 / v16
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 20.0
                                        v16 = v16 * v174
                                        v20 = -16237.67139764253
                                        v20 = v20 / v6
                                        v30 = -39.4
                                        v5 = 6
                                        v36 = v14[v5]
                                        v38 = 0.34
                                        v5 = 6
                                        v42 = v14[v5]
                                        v42 = v34 - v42
                                        v38 = v38 * v42
                                        v36 = v36 + v38
                                        v30 = v30 * v36
                                        _res = math.exp(v30)
                                        v30 = _res
                                        v20 = v20 * v30
                                        _res = math.exp(v20)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v20 = 6.679787671999999e-06
                                        v20 = v26 / v20
                                        v30 = 6.679787671999999e-06
                                        v30 = v34 / v30
                                        v20 = v20 - v30
                                        v16 = v16 * v20
                                        v122 = v12 - v16
                                        v12 = 0.0
                                        v5 = (1 if v122 > v12 else (-1 if v122 < v12 else 0))
                                        if v5 != 0: pc = 4494; continue
                                        pc = 3978; continue
                                    elif pc == 3978:
                                        v188 = v34
                                        v186 = v34
                                        pc = 3982; continue
                                    elif pc == 3982:
                                        v12 = v186 - v188
                                        _res = abs(v12)
                                        v12 = _res
                                        v16 = 2.0
                                        v12 = v12 * v16
                                        v16 = v186 + v188
                                        v12 = v12 / v16
                                        v16 = 0.001
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 > 0: pc = 3828; continue
                                        pc = 4005; continue
                        else:
                            if pc < 4494:
                                if pc < 4256:
                                    if pc == 4005:
                                        v12 = 0.5
                                        v16 = v186 + v188
                                        v12 = v12 * v16
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 - v16
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 0.1
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 4208; continue
                                        pc = 4052; continue
                                    elif pc == 4052:
                                        v34 = v28
                                        pc = 4054; continue
                                    elif pc == 4054:
                                        v12 = 100.0
                                        v12 = v34 / v12
                                        v34 = v34 + v12
                                        v33 = 0
                                        v36 = v28
                                        v38 = v6
                                        v40 = v32
                                        _res = Phys.diffCGrow(v33, v34, v36, v38, v40)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v16 = v34 / v16
                                        v20 = 6.679787671999999e-06
                                        v20 = v28 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v16 = 6.679787671999999e-06
                                        v16 = v34 / v16
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 20.0
                                        v16 = v16 * v174
                                        v20 = -16237.67139764253
                                        v20 = v20 / v6
                                        v30 = -39.4
                                        v5 = 6
                                        v36 = v14[v5]
                                        v38 = 0.34
                                        v5 = 6
                                        v42 = v14[v5]
                                        v42 = v34 - v42
                                        v38 = v38 * v42
                                        v36 = v36 + v38
                                        v30 = v30 * v36
                                        _res = math.exp(v30)
                                        v30 = _res
                                        v20 = v20 * v30
                                        _res = math.exp(v20)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v20 = 6.679787671999999e-06
                                        v20 = v26 / v20
                                        v30 = 6.679787671999999e-06
                                        v30 = v34 / v30
                                        v20 = v20 - v30
                                        v16 = v16 * v20
                                        v122 = v12 - v16
                                        v12 = 0.0
                                        v5 = (1 if v122 > v12 else (-1 if v122 < v12 else 0))
                                        if v5 < 0: pc = 4054; continue
                                        pc = 4204; continue
                                    elif pc == 4204:
                                        v188 = v34
                                        v186 = v34
                                        pc = 4208; continue
                                    elif pc == 4208:
                                        v12 = 0.5
                                        v16 = v186 + v188
                                        v12 = v12 * v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v26 - v12
                                        _res = abs(v12)
                                        v12 = _res
                                        v12 = v12 / v26
                                        v16 = 0.001
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 4277; continue
                                        pc = 4256; continue
                                else:
                                    if pc == 4256:
                                        v5 = 1
                                        _res = bool(v5)
                                        v5 = _res
                                        v0 = v128
                                        _res = v4.set(v0, v5)
                                        _res = float(v26)
                                        v5 = _res
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 4277; continue
                                    elif pc == 4277:
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v12 = v12 / v16
                                        v5 = 6
                                        v16 = v14[v5]
                                        v20 = 3.0
                                        v16 = v16 * v20
                                        v20 = 7.0449995044e-06
                                        v16 = v16 / v20
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 4508; continue
                                        pc = 4316; continue
                                    elif pc == 4316:
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v12 = v12 / v16
                                        v16 = 6.679787671999999e-06
                                        v16 = v28 / v16
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 4508; continue
                                        pc = 4348; continue
                                    elif pc == 4348:
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 4508; continue
                                        pc = 4368; continue
                                    elif pc == 4368:
                                        v37 = 0
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v38 = _res
                                        v40 = v28
                                        v42 = v6
                                        v44 = v32
                                        _res = Phys.diffCGrow(v37, v38, v40, v42, v44)
                                        v12 = _res
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v20 = 6.679787671999999e-06
                                        v20 = v28 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 3481; continue
                            else:
                                if pc < 4529:
                                    if pc == 4494:
                                        v12 = 0.0
                                        v5 = (1 if v122 > v12 else (-1 if v122 < v12 else 0))
                                        if v5 <= 0: pc = 4504; continue
                                        pc = 4500; continue
                                    elif pc == 4500:
                                        v186 = v34
                                        pc = 3982; continue
                                    elif pc == 4504:
                                        v188 = v34
                                        pc = 3982; continue
                                    elif pc == 4508:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 3481; continue
                                    elif pc == 4523:
                                        v114 = 0.0
                                        v120 = 0.0
                                        v128 = 1
                                        pc = 4529; continue
                                else:
                                    if pc == 4529:
                                        v0 = v128
                                        v1 = v132
                                        if v0 > v1: pc = 4733; continue
                                        pc = 4535; continue
                                    elif pc == 4535:
                                        v0 = v86
                                        v12 = v0.dCur
                                        v16 = 1e-06
                                        v12 = v12 * v16
                                        v16 = 2.8
                                        v20 = 2.0
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v0 = v65
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v20 = 7.4
                                        v30 = 2.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v0 = v66
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v114 = v114 + v12
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 2.0
                                        v0 = v16
                                        _res = (v12 ** v0)
                                        v12 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v0 = v65
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v20 = 2.1
                                        v16 = v16 * v20
                                        v0 = v66
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v30 = 10.5
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v120 = v120 + v12
                                        v128 = v128 + 1
                                        pc = 4529; continue
                                    elif pc == 4733:
                                        v5 = 3
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 8357; continue
                                        pc = 4738; continue
                                    elif pc == 4738:
                                        v140 = 1.0
                                        pc = 4740; continue
                                    elif pc == 4740:
                                        v12 = 12.0
                                        v0 = v179
                                        v0 = v0.au
                                        v16 = v0
                                        v12 = v12 * v16
                                        v12 = v12 * v120
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v12 = v12 * v118
                                        v12 = v12 * v140
                                        v0 = v83
                                        v0.pf = v12
                                        v12 = 1.27
                                        v16 = 1.0
                                        v16 = v16 - v156
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v12 = v12 * v114
                                        v12 = v12 * v118
                                        v0 = v83
                                        v0.sAu = v12
                                        pc = 4791; continue
                                    elif pc == 4791:
                                        v5 = 3
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 4957; continue
                                        pc = 4796; continue
                    else:
                        if pc < 6569:
                            if pc < 5373:
                                if pc < 4957:
                                    if pc == 4796:
                                        v5 = 3
                                        v5 = v124[v5]
                                        if v5 != 0: pc = 4957; continue
                                        pc = 4801; continue
                                    elif pc == 4801:
                                        v12 = 2.0
                                        v16 = -2.0
                                        v5 = 3
                                        v20 = v87[v5]
                                        v16 = v16 / v20
                                        v130 = v12 * v16
                                        v0 = self
                                        v5 = v0.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        _res = CEquil.wcEquilAu_AuCem(v6, v9)
                                        v12 = _res
                                        _res = Chemistry.ytCAu(v5, v12)
                                        v40 = _res
                                        if v125 == 0: pc = 10129; continue
                                        pc = 4830; continue
                                    elif pc == 4830:
                                        v12 = 6.679787671999999e-06
                                        v12 = v26 / v12
                                        v16 = 6.679787671999999e-06
                                        v16 = v40 / v16
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 10125; continue
                                        pc = 4848; continue
                                    elif pc == 4848:
                                        v37 = 0
                                        v38 = v26
                                        v42 = v6
                                        v44 = v32
                                        _res = Phys.diffCGrow(v37, v38, v40, v42, v44)
                                        v12 = _res
                                        v16 = 6.35
                                        v12 = v12 * v16
                                        v12 = v12 / v130
                                        v16 = 6.679787671999999e-06
                                        v16 = v26 / v16
                                        v20 = 6.679787671999999e-06
                                        v20 = v40 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v5 = 6
                                        v16 = v10[v5]
                                        v20 = 2.3218770430000003e-05
                                        v16 = v16 / v20
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v126 = v12 / v16
                                        pc = 4915; continue
                                    elif pc == 4915:
                                        v12 = 0.3
                                        v0 = v86
                                        v0 = v0.dCur
                                        v16 = v0
                                        v20 = 1e-06
                                        v16 = v16 * v20
                                        v12 = v12 / v16
                                        v0 = v179
                                        v0 = v0.au
                                        v16 = v0
                                        v12 = v12 * v16
                                        v12 = v12 * v126
                                        v12 = v12 * v118
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v0 = v83
                                        v0.pe = v12
                                        pc = 4957; continue
                                else:
                                    if pc == 4957:
                                        v5 = 4
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 7016; continue
                                        pc = 4962; continue
                                    elif pc == 4962:
                                        v5 = 4
                                        v5 = v124[v5]
                                        if v5 != 0: pc = 7016; continue
                                        pc = 4967; continue
                                    elif pc == 4967:
                                        v129 = v129 + 1
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v68
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v69
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v70
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v71
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v72
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v73
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v74
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v75
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v76
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v77
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v78
                                        _res = v0.add(v5)
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v79
                                        _res = v0.add(v5)
                                        v5 = 6
                                        v12 = v46[v5]
                                        v5 = 6
                                        v16 = v14[v5]
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 > 0: pc = 10907; continue
                                        pc = 5111; continue
                                    elif pc == 5111:
                                        v43 = 0
                                        v44 = v6
                                        v47 = v46
                                        v48 = v10
                                        _res = Phys.eDriveEnergy(v43, v44, v46, v47, v48)
                                        v96 = _res
                                        pc = 5123; continue
                                    elif pc == 5123:
                                        v88 = 0.0
                                        v50 = 0.0
                                        v52 = 1.0
                                        v54 = 1.0
                                        v12 = 16000.0
                                        v16 = 50000.0
                                        v0 = v190
                                        v0 = v0.c
                                        v20 = v0
                                        v30 = 1.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 18000.0
                                        v0 = v190
                                        v0 = v0.mn
                                        v20 = v0
                                        v30 = 1.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 3000.0
                                        v0 = v190
                                        v0 = v0.si
                                        v20 = v0
                                        v30 = 1.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 32000.0
                                        v0 = v190
                                        v0 = v0.mo
                                        v20 = v0
                                        v30 = 1.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 12000.0
                                        v0 = v190
                                        v0 = v0.cr
                                        v20 = v0
                                        v30 = 1.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 9000.0
                                        v0 = v190
                                        v0 = v0.ni
                                        v20 = v0
                                        v30 = 1.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 9000.0
                                        v0 = v190
                                        v0 = v0.cu
                                        v20 = v0
                                        v30 = 1.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v154 = v12 + v16
                                        v12 = 200000.0
                                        v0 = v190
                                        v0 = v0.b
                                        v16 = v0
                                        v20 = 1.0
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v94 = v12 * v16
                                        v5 = CLB.S_B
                                        v9 = 0
                                        v12 = v5[v9]
                                        v16 = 0.01
                                        v12 = v12 * v16
                                        _res = abs(v96)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v16 = v154 + v94
                                        v12 = v12 - v16
                                        v16 = 8.314
                                        v12 = v12 / v16
                                        v12 = v12 / v6
                                        v16 = 600.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 10919; continue
                                        pc = 5373; continue
                            else:
                                if pc < 5914:
                                    if pc == 5373:
                                        v5 = CLB.S_B
                                        v9 = 0
                                        v12 = v5[v9]
                                        v16 = 0.01
                                        v12 = v12 * v16
                                        _res = abs(v96)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v16 = v154 + v94
                                        v12 = v12 - v16
                                        v16 = 8.314
                                        v12 = v12 / v16
                                        v12 = v12 / v6
                                        _res = math.exp(v12)
                                        v100 = _res
                                        pc = 5407; continue
                                    elif pc == 5407:
                                        v5 = CLB.S_B
                                        v9 = 0
                                        v12 = v5[v9]
                                        v16 = 0.01
                                        v12 = v12 * v16
                                        _res = abs(v96)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v16 = v52 * v154
                                        v12 = v12 - v16
                                        v16 = 8.314
                                        v12 = v12 / v16
                                        v12 = v12 / v6
                                        v16 = 600.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 10926; continue
                                        pc = 5446; continue
                                    elif pc == 5446:
                                        v5 = CLB.S_B
                                        v9 = 0
                                        v12 = v5[v9]
                                        v16 = 0.01
                                        v12 = v12 * v16
                                        _res = abs(v96)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v16 = v154 + v94
                                        v16 = v16 * v52
                                        v12 = v12 - v16
                                        v16 = 8.314
                                        v12 = v12 / v16
                                        v12 = v12 / v6
                                        _res = math.exp(v12)
                                        v98 = _res
                                        pc = 5482; continue
                                    elif pc == 5482:
                                        v5 = CLB.S_B
                                        v9 = 1
                                        v12 = v5[v9]
                                        v16 = 0.01
                                        v12 = v12 * v16
                                        _res = abs(v96)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 - v154
                                        v16 = 8.314
                                        v12 = v12 / v16
                                        v12 = v12 / v6
                                        _res = math.exp(v12)
                                        v102 = _res
                                        v5 = CLB.S_B
                                        v9 = 2
                                        v12 = v5[v9]
                                        v16 = 0.01
                                        v12 = v12 * v16
                                        _res = abs(v96)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v16 = v154 + v94
                                        v12 = v12 - v16
                                        v16 = 8.314
                                        v12 = v12 / v16
                                        v12 = v12 / v6
                                        _res = math.exp(v12)
                                        v104 = _res
                                        v5 = CLB.S_B
                                        v9 = 3
                                        v12 = v5[v9]
                                        v16 = 1.0
                                        v16 = v16 - v156
                                        v12 = v12 * v16
                                        v5 = CLB.S_B
                                        v9 = 4
                                        v16 = v5[v9]
                                        v16 = v16 * v156
                                        v12 = v12 + v16
                                        v16 = 0.01
                                        v12 = v12 * v16
                                        _res = abs(v96)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v156
                                        v16 = v16 * v94
                                        v16 = v16 + v154
                                        v12 = v12 - v16
                                        v16 = 8.314
                                        v12 = v12 / v16
                                        v12 = v12 / v6
                                        _res = math.exp(v12)
                                        v108 = _res
                                        v5 = CLB.S_B
                                        v9 = 3
                                        v12 = v5[v9]
                                        v16 = 1.0
                                        v16 = v16 - v156
                                        v12 = v12 * v16
                                        v5 = CLB.S_B
                                        v9 = 4
                                        v16 = v5[v9]
                                        v16 = v16 * v156
                                        v12 = v12 + v16
                                        v16 = 0.01
                                        v12 = v12 * v16
                                        _res = abs(v96)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v156
                                        v16 = v16 * v54
                                        v16 = v16 + v156
                                        v20 = v154 + v94
                                        v16 = v16 * v20
                                        v12 = v12 - v16
                                        v16 = 8.314
                                        v12 = v12 / v16
                                        v12 = v12 / v6
                                        _res = math.exp(v12)
                                        v106 = _res
                                        v5 = CLB.S_B
                                        v9 = 5
                                        v12 = v5[v9]
                                        v16 = 0.01
                                        v12 = v12 * v16
                                        _res = abs(v96)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 - v154
                                        v16 = 8.314
                                        v12 = v12 / v16
                                        v12 = v12 / v6
                                        _res = math.exp(v12)
                                        v110 = _res
                                        v5 = CLB.S_B
                                        v9 = 6
                                        v12 = v5[v9]
                                        v16 = 0.01
                                        v12 = v12 * v16
                                        _res = abs(v96)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 - v154
                                        v16 = 8.314
                                        v12 = v12 / v16
                                        v12 = v12 / v6
                                        _res = math.exp(v12)
                                        v112 = _res
                                        v5 = CLB.N_B
                                        v9 = 0
                                        v12 = v5[v9]
                                        v16 = 1.0
                                        v16 = v16 - v156
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v0 = v86
                                        v0 = v0.dSRex
                                        v16 = v0
                                        v20 = 1e-06
                                        v16 = v16 * v20
                                        v16 = v100 / v16
                                        v0 = v179
                                        v0 = v0.srx
                                        v20 = v0
                                        v16 = v16 * v20
                                        v0 = v86
                                        v0 = v0.d0
                                        v20 = v0
                                        v30 = 1e-06
                                        v20 = v20 * v30
                                        v20 = v98 / v20
                                        v30 = 1.0
                                        v0 = v179
                                        v0 = v0.srx
                                        v36 = v0
                                        v30 = v30 - v36
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v68
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        v5 = CLB.N_B
                                        v9 = 1
                                        v12 = v5[v9]
                                        v16 = 1.0
                                        v0 = v179
                                        v0 = v0.pf
                                        v20 = v0
                                        v16 = v16 - v20
                                        v20 = 0.6666667
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v0 = v86
                                        v0 = v0.dCur
                                        v16 = v0
                                        v20 = 1e-06
                                        v16 = v16 * v20
                                        v12 = v12 / v16
                                        v12 = v12 * v156
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v12 = v12 * v102
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v69
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        v12 = 1.0
                                        v0 = v179
                                        v0 = v0.srx
                                        v16 = v0
                                        v12 = v12 - v16
                                        v0 = v179
                                        v0 = v0.ba
                                        v16 = v0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 10933; continue
                                        pc = 5894; continue
                                    elif pc == 5894:
                                        v5 = CLB.N_B
                                        v9 = 2
                                        v12 = v5[v9]
                                        v12 = v12 * v50
                                        v12 = v12 * v104
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v70
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        pc = 5914; continue
                                else:
                                    if pc == 5914:
                                        v5 = CLB.N_B
                                        v9 = 3
                                        v12 = v5[v9]
                                        v5 = v129 + -1
                                        v0 = v74
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v5 = v129 + -1
                                        v0 = v75
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v0 = v179
                                        v0 = v0.srx
                                        v16 = v0
                                        v16 = v16 * v108
                                        v20 = 1.0
                                        v0 = v179
                                        v0 = v0.srx
                                        v30 = v0
                                        v20 = v20 - v30
                                        v20 = v20 * v106
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v71
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        v5 = CLB.N_B
                                        v9 = 4
                                        v12 = v5[v9]
                                        v0 = v86
                                        v0 = v0.dCur
                                        v16 = v0
                                        v20 = 1e-06
                                        v16 = v16 * v20
                                        v12 = v12 / v16
                                        v12 = v12 * v158
                                        v0 = v179
                                        v0 = v0.au
                                        v16 = v0
                                        v20 = 0.6666667
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 * v110
                                        v16 = 1.0
                                        v20 = 1.45e-08
                                        v30 = 0.0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v72
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        v12 = 1.0
                                        v0 = v179
                                        v0 = v0.srx
                                        v16 = v0
                                        v12 = v12 - v16
                                        v0 = v179
                                        v0 = v0.ba
                                        v16 = v0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 10948; continue
                                        pc = 6093; continue
                                    elif pc == 6093:
                                        v0 = v179
                                        v12 = v0.au
                                        v16 = 1.0
                                        v0 = v179
                                        v0 = v0.srx
                                        v20 = v0
                                        v16 = v16 - v20
                                        v0 = v179
                                        v0 = v0.ba
                                        v20 = v0
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v5 = CLB.N_B
                                        v9 = 5
                                        v16 = v5[v9]
                                        v12 = v12 * v16
                                        v5 = v129 + -1
                                        v0 = v76
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 * v112
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v73
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        pc = 6153; continue
                                    elif pc == 6153:
                                        v5 = v129 + -1
                                        v0 = v74
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v68
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v12 = v12 + v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v74
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        v5 = v129 + -1
                                        v0 = v75
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v69
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v12 = v12 + v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v75
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        v5 = v129 + -1
                                        v0 = v76
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v70
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v12 = v12 + v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v76
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        v5 = v129 + -1
                                        v0 = v77
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v71
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v12 = v12 + v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v77
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        v5 = v129 + -1
                                        v0 = v78
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v72
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v12 = v12 + v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v78
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        v5 = v129 + -1
                                        v0 = v79
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v73
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v12 = v12 + v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v79
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        v0 = v68
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v69
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v0 = v70
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v12 = v12 * v118
                                        v150 = v150 + v12
                                        v12 = 0.63
                                        v16 = v170 - v6
                                        v20 = 1.0
                                        v16 = v16 + v20
                                        v20 = -1.2
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v16 = 1e-06
                                        v180 = v12 * v16
                                        v12 = 2.0
                                        v16 = v170 - v6
                                        v20 = 1.0
                                        v16 = v16 + v20
                                        v20 = -0.0
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v16 = 1e-06
                                        v142 = v12 * v16
                                        v0 = v86
                                        v12 = v0.dCur
                                        v16 = 1e-06
                                        v12 = v12 * v16
                                        v0 = v179
                                        v0 = v0.au
                                        v16 = v0
                                        v20 = 0.333333
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v144 = v12 * v16
                                        v5 = (1 if v142 > v144 else (-1 if v142 < v144 else 0))
                                        if v5 <= 0: pc = 6559; continue
                                        pc = 6557; continue
                                    elif pc == 6557:
                                        v142 = v144
                                        pc = 6559; continue
                                    elif pc == 6559:
                                        v5 = (1 if v142 > v88 else (-1 if v142 < v88 else 0))
                                        if v5 <= 0: pc = 6571; continue
                                        pc = 6563; continue
                                    elif pc == 6563:
                                        v12 = 0.0
                                        v5 = (1 if v88 > v12 else (-1 if v88 < v12 else 0))
                                        if v5 == 0: pc = 6571; continue
                                        pc = 6569; continue
                        else:
                            if pc < 7202:
                                if pc < 7014:
                                    if pc == 6569:
                                        v142 = v88
                                        pc = 6571; continue
                                    elif pc == 6571:
                                        v0 = v86
                                        v12 = v0.dCur
                                        v16 = 1e-06
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v0 = v179
                                        v0 = v0.pf
                                        v20 = v0
                                        v16 = v16 - v20
                                        v20 = 0.666667
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 2.0
                                        v12 = v12 / v16
                                        v16 = 3.14
                                        v12 = v12 / v16
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v12 = v12 * v118
                                        v0 = v68
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v0 = v69
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 + v20
                                        v0 = v71
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v12 = v12 * v180
                                        v12 = v12 * v142
                                        v0 = v83
                                        v0.sB = v12
                                        v0 = v179
                                        v12 = v0.au
                                        v12 = v12 * v118
                                        v0 = v68
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v0 = v69
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 + v20
                                        v0 = v71
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 + v20
                                        v0 = v72
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v16 = 2.0
                                        v0 = v180
                                        v2 = v16
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 * v142
                                        v0 = v83
                                        v0.b = v12
                                        v0 = v179
                                        v12 = v0.au
                                        v12 = v12 * v118
                                        v0 = v70
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v0 = v73
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v16 = 2.0
                                        v0 = v180
                                        v2 = v16
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 * v142
                                        v0 = v83
                                        v0.ba = v12
                                        v12 = 2.0
                                        v0 = v180
                                        _res = (v0 ** v12)
                                        v12 = _res
                                        v0 = v190
                                        _res = Phys.diffCFerrite(v6, v0)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v5 = 6
                                        v16 = v46[v5]
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v166 = v12 * v16
                                        v0 = v72
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 1e-100
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 10967; continue
                                        pc = 6893; continue
                                    elif pc == 6893:
                                        v12 = 0.0
                                        v0 = v179
                                        v0 = v0.au
                                        v16 = v0
                                        v20 = 1.0
                                        v0 = v179
                                        v0 = v0.pf
                                        v30 = v0
                                        v20 = v20 - v30
                                        v16 = v16 / v20
                                        v20 = 0.6666667
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v0 = v74
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v0 = v75
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 + v20
                                        v0 = v77
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v0 = v72
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v164 = v12 / v16
                                        v5 = (1 if v166 > v164 else (-1 if v166 < v164 else 0))
                                        if v5 > 0: pc = 10963; continue
                                        pc = 6998; continue
                                    elif pc == 6998:
                                        v134 = 1.0
                                        pc = 7000; continue
                                    elif pc == 7000:
                                        v136 = 1.0
                                        v5 = 4
                                        v12 = v87[v5]
                                        v16 = -950.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 10971; continue
                                        pc = 7014; continue
                                else:
                                    if pc == 7014:
                                        v178 = 2
                                        pc = 7016; continue
                                    elif pc == 7016:
                                        v5 = 5
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 7152; continue
                                        pc = 7021; continue
                                    elif pc == 7021:
                                        v12 = 0.0224
                                        v16 = 0.0107
                                        v0 = v182
                                        v0 = v0.c
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 - v16
                                        v16 = 0.0007
                                        v0 = v182
                                        v0 = v0.mn
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 - v16
                                        v16 = 0.00012
                                        v0 = v182
                                        v0 = v0.cr
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 - v16
                                        v16 = 5e-05
                                        v0 = v182
                                        v0 = v0.ni
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 - v16
                                        v16 = 0.0001
                                        v0 = v182
                                        v0 = v0.mo
                                        v20 = v0
                                        v16 = v16 * v20
                                        v138 = v12 - v16
                                        v0 = v179
                                        v12 = v0.aum
                                        v16 = 1.0
                                        v0 = v138
                                        v0 = -v0
                                        v20 = v0
                                        v30 = v172 - v6
                                        v20 = v20 * v30
                                        _res = math.exp(v20)
                                        v20 = _res
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v0 = v179
                                        v0 = v0.m
                                        v16 = v0
                                        v12 = v12 - v16
                                        v0 = v83
                                        v0.m = v12
                                        v0 = v83
                                        v12 = v0.m
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 7152; continue
                                        pc = 7146; continue
                                    elif pc == 7146:
                                        v12 = 0.0
                                        v0 = v83
                                        v0.m = v12
                                        pc = 7152; continue
                                    elif pc == 7152:
                                        v0 = v83
                                        v12 = v0.pf
                                        v0 = v83
                                        v0 = v0.pe
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = v83
                                        v0 = v0.b
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = v83
                                        v0 = v0.ba
                                        v16 = v0
                                        v12 = v12 + v16
                                        v16 = 0.01
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 10975; continue
                                        pc = 7189; continue
                                    elif pc == 7189:
                                        v0 = v83
                                        v12 = v0.sAu
                                        v16 = 0.01
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 10975; continue
                                        pc = 7202; continue
                            else:
                                if pc < 7296:
                                    if pc == 7202:
                                        v0 = v83
                                        v12 = v0.sB
                                        v16 = 0.01
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 10975; continue
                                        pc = 7215; continue
                                    elif pc == 7215:
                                        if v148 == 0: pc = 10975; continue
                                        pc = 7217; continue
                                    elif pc == 7217:
                                        if v147 == 0: pc = 10975; continue
                                        pc = 7219; continue
                                    elif pc == 7219:
                                        v0 = v179
                                        v12 = v0.pf
                                        v0 = v83
                                        v0 = v0.pf
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = v179
                                        v0.pf = v12
                                        v0 = v179
                                        v12 = v0.pe
                                        v0 = v83
                                        v0 = v0.pe
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = v179
                                        v0.pe = v12
                                        v0 = v179
                                        v12 = v0.b
                                        v0 = v83
                                        v0 = v0.b
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = v83
                                        v0 = v0.ba
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = v179
                                        v0.b = v12
                                        v5 = 1
                                        v0 = v178
                                        if v0 != v5: pc = 7296; continue
                                        pc = 7280; continue
                                    elif pc == 7280:
                                        v0 = v179
                                        v12 = v0.bg
                                        v0 = v83
                                        v0 = v0.b
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = v179
                                        v0.bg = v12
                                        pc = 7296; continue
                                else:
                                    if pc == 7296:
                                        v5 = 2
                                        v0 = v178
                                        if v0 != v5: pc = 7317; continue
                                        pc = 7301; continue
                                    elif pc == 7301:
                                        v0 = v179
                                        v12 = v0.bu
                                        v0 = v83
                                        v0 = v0.b
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = v179
                                        v0.bu = v12
                                        pc = 7317; continue
                                    elif pc == 7317:
                                        v0 = v179
                                        v12 = v0.ba
                                        v0 = v83
                                        v0 = v0.ba
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = v179
                                        v0.ba = v12
                                        v0 = v179
                                        v12 = v0.m
                                        v0 = v83
                                        v0 = v0.m
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = v179
                                        v0.m = v12
                                        v0 = v83
                                        v12 = v0.sAu
                                        v156 = v156 + v12
                                        v0 = v83
                                        v12 = v0.sB
                                        v158 = v158 + v12
                                        v12 = 1.0
                                        v5 = (1 if v156 > v12 else (-1 if v156 < v12 else 0))
                                        if v5 <= 0: pc = 7369; continue
                                        pc = 7367; continue
                                    elif pc == 7367:
                                        v156 = 1.0
                                        pc = 7369; continue
                                    elif pc == 7369:
                                        v12 = 1.0
                                        v5 = (1 if v158 > v12 else (-1 if v158 < v12 else 0))
                                        if v5 <= 0: pc = 7377; continue
                                        pc = 7375; continue
                                    elif pc == 7375:
                                        v158 = 1.0
                                        pc = 7377; continue
            else:
                if pc < 10061:
                    if pc < 8435:
                        if pc < 8101:
                            if pc < 7961:
                                if pc < 7651:
                                    if pc == 7377:
                                        v0 = v182
                                        v12 = v0.c
                                        v0 = v182
                                        _res = CEquil.wcEquilFe_AuFe(v6, v0)
                                        v16 = _res
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 7627; continue
                                        pc = 7391; continue
                                    elif pc == 7391:
                                        v5 = 6
                                        v9 = 6
                                        v12 = v8[v9]
                                        v9 = 6
                                        v16 = v8[v9]
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v9 = 6
                                        v20 = v14[v9]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v0 = v83
                                        v0 = v0.pf
                                        v20 = v0
                                        v16 = v16 * v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 / v20
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v8[v5] = v12
                                        v5 = 7
                                        v12 = 1.0
                                        v9 = 6
                                        v16 = v8[v9]
                                        v12 = v12 - v16
                                        v8[v5] = v12
                                        v0 = v182
                                        v12 = v0.c
                                        v0 = v182
                                        v0 = v0.c
                                        v16 = v0
                                        v0 = v182
                                        _res = CEquil.wcEquilFe_AuFe(v6, v0)
                                        v20 = _res
                                        v16 = v16 - v20
                                        v0 = v83
                                        v0 = v0.pf
                                        v20 = v0
                                        v16 = v16 * v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 / v20
                                        v12 = v12 + v16
                                        v0 = v182
                                        v0.c = v12
                                        v5 = 6
                                        v12 = v8[v5]
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v0 = v19
                                        v0.c = v12
                                        v5 = 6
                                        v9 = 6
                                        v12 = v46[v9]
                                        v9 = 6
                                        v16 = v46[v9]
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v9 = 6
                                        v20 = v14[v9]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v0 = v83
                                        v0 = v0.pf
                                        v20 = v0
                                        v16 = v16 * v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 / v20
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v46[v5] = v12
                                        v5 = 7
                                        v12 = 1.0
                                        v9 = 6
                                        v16 = v46[v9]
                                        v12 = v12 - v16
                                        v46[v5] = v12
                                        v0 = v183
                                        v12 = v0.c
                                        v0 = v183
                                        v0 = v0.c
                                        v16 = v0
                                        v0 = v182
                                        _res = CEquil.wcEquilFe_AuFe(v6, v0)
                                        v20 = _res
                                        v16 = v16 - v20
                                        v0 = v83
                                        v0 = v0.pf
                                        v20 = v0
                                        v16 = v16 * v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 / v20
                                        v12 = v12 + v16
                                        v0 = v183
                                        v0.c = v12
                                        v5 = 6
                                        v12 = v46[v5]
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v0 = v190
                                        v0.c = v12
                                        pc = 7627; continue
                                    elif pc == 7627:
                                        v5 = 4
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 7860; continue
                                        pc = 7632; continue
                                    elif pc == 7632:
                                        v5 = 4
                                        v5 = v124[v5]
                                        if v5 != 0: pc = 7860; continue
                                        pc = 7637; continue
                                    elif pc == 7637:
                                        v0 = v182
                                        v12 = v0.c
                                        v0 = v182
                                        _res = CEquil.wcEquilFe_AuFe(v6, v0)
                                        v16 = _res
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 7860; continue
                                        pc = 7651; continue
                                else:
                                    if pc == 7651:
                                        v5 = 6
                                        v9 = 6
                                        v12 = v46[v9]
                                        v9 = 6
                                        v16 = v46[v9]
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v9 = 6
                                        v20 = v14[v9]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v16 = v16 * v134
                                        v0 = v83
                                        v0 = v0.b
                                        v20 = v0
                                        v16 = v16 * v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 / v20
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v9 = 6
                                        v16 = v46[v9]
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v9 = 6
                                        v20 = v14[v9]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v16 = v16 * v136
                                        v0 = v83
                                        v0 = v0.ba
                                        v20 = v0
                                        v16 = v16 * v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 / v20
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v46[v5] = v12
                                        v5 = 7
                                        v12 = 1.0
                                        v9 = 6
                                        v16 = v46[v9]
                                        v12 = v12 - v16
                                        v46[v5] = v12
                                        v0 = v183
                                        v12 = v0.c
                                        v0 = v183
                                        v0 = v0.c
                                        v16 = v0
                                        v0 = v182
                                        _res = CEquil.wcEquilFe_AuFe(v6, v0)
                                        v20 = _res
                                        v16 = v16 - v20
                                        v16 = v16 * v134
                                        v0 = v83
                                        v0 = v0.b
                                        v20 = v0
                                        v16 = v16 * v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 / v20
                                        v12 = v12 + v16
                                        v0 = v183
                                        v0 = v0.c
                                        v16 = v0
                                        v0 = v182
                                        _res = CEquil.wcEquilFe_AuFe(v6, v0)
                                        v20 = _res
                                        v16 = v16 - v20
                                        v16 = v16 * v136
                                        v0 = v83
                                        v0 = v0.ba
                                        v20 = v0
                                        v16 = v16 * v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 / v20
                                        v12 = v12 + v16
                                        v0 = v183
                                        v0.c = v12
                                        v5 = 6
                                        v12 = v46[v5]
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v0 = v190
                                        v0.c = v12
                                        pc = 7860; continue
                                    elif pc == 7860:
                                        v5 = 6
                                        v28 = v8[v5]
                                        v0 = v179
                                        v12 = v0.au
                                        v0 = v83
                                        v0 = v0.pf
                                        v16 = v0
                                        v12 = v12 - v16
                                        v0 = v83
                                        v0 = v0.pe
                                        v16 = v0
                                        v12 = v12 - v16
                                        v0 = v83
                                        v0 = v0.b
                                        v16 = v0
                                        v12 = v12 - v16
                                        v0 = v83
                                        v0 = v0.ba
                                        v16 = v0
                                        v12 = v12 - v16
                                        v0 = v83
                                        v0 = v0.m
                                        v16 = v0
                                        v12 = v12 - v16
                                        v0 = v179
                                        v0.au = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = v5.tempPF
                                        v16 = -1.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 != 0: pc = 7949; continue
                                        pc = 7923; continue
                                    elif pc == 7923:
                                        v0 = v179
                                        v12 = v0.pf
                                        v16 = 0.01
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 < 0: pc = 7949; continue
                                        pc = 7936; continue
                                    elif pc == 7936:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 273.15
                                        v12 = v6 - v12
                                        v5.tempPF = v12
                                        pc = 7949; continue
                                    elif pc == 7949:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = v5.tempPE
                                        v16 = -1.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 != 0: pc = 7987; continue
                                        pc = 7961; continue
                            else:
                                if pc < 8025:
                                    if pc == 7961:
                                        v0 = v179
                                        v12 = v0.pe
                                        v16 = 0.01
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 < 0: pc = 7987; continue
                                        pc = 7974; continue
                                    elif pc == 7974:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 273.15
                                        v12 = v6 - v12
                                        v5.tempPE = v12
                                        pc = 7987; continue
                                    elif pc == 7987:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = v5.tempB
                                        v16 = -1.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 != 0: pc = 8025; continue
                                        pc = 7999; continue
                                    elif pc == 7999:
                                        v0 = v179
                                        v12 = v0.b
                                        v16 = 0.01
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 < 0: pc = 8025; continue
                                        pc = 8012; continue
                                    elif pc == 8012:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 273.15
                                        v12 = v6 - v12
                                        v5.tempB = v12
                                        pc = 8025; continue
                                else:
                                    if pc == 8025:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = v5.tempM
                                        v16 = -1.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 != 0: pc = 8063; continue
                                        pc = 8037; continue
                                    elif pc == 8037:
                                        v0 = v179
                                        v12 = v0.m
                                        v16 = 0.01
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 < 0: pc = 8063; continue
                                        pc = 8050; continue
                                    elif pc == 8050:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 273.15
                                        v12 = v6 - v12
                                        v5.tempM = v12
                                        pc = 8063; continue
                                    elif pc == 8063:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = v5.tempF
                                        v16 = -1.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 != 0: pc = 8101; continue
                                        pc = 8075; continue
                                    elif pc == 8075:
                                        v0 = v179
                                        v12 = v0.au
                                        v16 = 0.01
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 > 0: pc = 8101; continue
                                        pc = 8088; continue
                                    elif pc == 8088:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 273.15
                                        v12 = v6 - v12
                                        v5.tempF = v12
                                        pc = 8101; continue
                        else:
                            if pc < 8302:
                                if pc < 8261:
                                    if pc == 8101:
                                        self.history.append({
                                            't': round(v162 + v176, 4),
                                            'temp_c': round(v6 - 273.15, 2),
                                            'au': round(v179.au * 100.0, 3),
                                            'pf': round(v179.pf * 100.0, 3),
                                            'pe': round(v179.pe * 100.0, 3),
                                            'gb': round(v179.bg * 100.0, 3),
                                            'ub': round(v179.bu * 100.0, 3),
                                            'ba': round(v179.ba * 100.0, 3),
                                            'm': round(v179.m * 100.0, 3),
                                            'd_au': round(v86.dCur, 2),
                                            'c_au': round(v182.c, 4),
                                        })
                                        v5 = 0
                                        v9 = 0
                                        v12 = v161[v9]
                                        v0 = v83
                                        v0 = v0.pf
                                        v16 = v0
                                        v20 = 273.15
                                        v20 = v6 - v20
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v161[v5] = v12
                                        v5 = 1
                                        v9 = 1
                                        v12 = v161[v9]
                                        v0 = v83
                                        v0 = v0.pe
                                        v16 = v0
                                        v20 = 273.15
                                        v20 = v6 - v20
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v161[v5] = v12
                                        v5 = 1
                                        v0 = v178
                                        if v0 != v5: pc = 8175; continue
                                        pc = 8152; continue
                                    elif pc == 8152:
                                        v5 = 2
                                        v9 = 2
                                        v12 = v161[v9]
                                        v0 = v83
                                        v0 = v0.b
                                        v16 = v0
                                        v20 = 273.15
                                        v20 = v6 - v20
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v161[v5] = v12
                                        pc = 8175; continue
                                    elif pc == 8175:
                                        v5 = 2
                                        v0 = v178
                                        if v0 != v5: pc = 8203; continue
                                        pc = 8180; continue
                                    elif pc == 8180:
                                        v5 = 3
                                        v9 = 3
                                        v12 = v161[v9]
                                        v0 = v83
                                        v0 = v0.b
                                        v16 = v0
                                        v20 = 273.15
                                        v20 = v6 - v20
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v161[v5] = v12
                                        pc = 8203; continue
                                    elif pc == 8203:
                                        v5 = 4
                                        v9 = 4
                                        v12 = v161[v9]
                                        v0 = v83
                                        v0 = v0.ba
                                        v16 = v0
                                        v20 = 273.15
                                        v20 = v6 - v20
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v161[v5] = v12
                                        v5 = 5
                                        v9 = 5
                                        v12 = v161[v9]
                                        v0 = v83
                                        v0 = v0.m
                                        v16 = v0
                                        v20 = 273.15
                                        v20 = v6 - v20
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v161[v5] = v12
                                        v176 = v176 + v118
                                        _res = self.timeStep()
                                        v118 = _res
                                        v12 = v176 + v118
                                        v5 = (1 if v12 > v116 else (-1 if v12 < v116 else 0))
                                        if v5 <= 0: pc = 8263; continue
                                        pc = 8261; continue
                                else:
                                    if pc == 8261:
                                        v118 = v116 - v176
                                        pc = 8263; continue
                                    elif pc == 8263:
                                        v0 = v179
                                        v12 = v0.au
                                        v5 = (1 if v12 > v152 else (-1 if v12 < v152 else 0))
                                        if v5 >= 0: pc = 8273; continue
                                        pc = 8271; continue
                                    elif pc == 8271:
                                        v176 = v116
                                        pc = 8273; continue
                                    elif pc == 8273:
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v12 = v162 + v176
                                        v0 = self
                                        _res = v0.initTemp(v5, v12)
                                        v12 = _res
                                        v16 = 273.15
                                        v6 = v12 + v16
                                        v5 = 0
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 1294; continue
                                        pc = 8297; continue
                                    elif pc == 8297:
                                        v5 = 1
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 1294; continue
                                        pc = 8302; continue
                            else:
                                if pc < 8357:
                                    if pc == 8302:
                                        v5 = 0
                                        v5 = v124[v5]
                                        if v5 != 0: pc = 1294; continue
                                        pc = 8307; continue
                                    elif pc == 8307:
                                        v0 = v179
                                        v12 = v0.pf
                                        v0 = v179
                                        v0 = v0.maxPF
                                        v16 = v0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 1294; continue
                                        pc = 8321; continue
                                    elif pc == 8321:
                                        v0 = v179
                                        v12 = v0.maxPF
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 < 0: pc = 1294; continue
                                        pc = 8331; continue
                                    elif pc == 8331:
                                        v12 = v162 + v176
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v0 = self
                                        v9 = v0.timeTemp
                                        v9 = len(v9)
                                        v9 = v9 + -1
                                        v5 = v5[v9]
                                        v9 = 0
                                        v16 = v5[v9]
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 > 0: pc = 1294; continue
                                        pc = 8353; continue
                                    elif pc == 8353:
                                        v132 = v132 + 1
                                        pc = 1294; continue
                                else:
                                    if pc == 8357:
                                        v12 = 0.0
                                        v5 = (1 if v156 > v12 else (-1 if v156 < v12 else 0))
                                        if v5 != 0: pc = 8367; continue
                                        pc = 8363; continue
                                    elif pc == 8363:
                                        v140 = 0.0
                                        pc = 4740; continue
                                    elif pc == 8367:
                                        v12 = 19.0
                                        v0 = v179
                                        v0 = v0.pe
                                        v16 = v0
                                        v20 = 0.6666667
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 / v156
                                        v16 = 50.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 8429; continue
                                        pc = 8398; continue
                                    elif pc == 8398:
                                        v12 = -19.0
                                        v0 = v179
                                        v0 = v0.pe
                                        v16 = v0
                                        v20 = 0.6666667
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 / v156
                                        _res = math.exp(v12)
                                        v140 = _res
                                        pc = 4740; continue
                                    elif pc == 8429:
                                        v140 = 0.0
                                        pc = 4740; continue
                                    elif pc == 8433:
                                        if v146 != 0: pc = 9064; continue
                                        pc = 8435; continue
                    else:
                        if pc < 9264:
                            if pc < 8903:
                                if pc < 8748:
                                    if pc == 8435:
                                        v12 = -0.06013952369497234
                                        v12 = v12 / v6
                                        v16 = 40000.0
                                        v20 = 94000.0
                                        v0 = v19
                                        v0 = v0.mn
                                        v30 = v0
                                        v36 = 0.31
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 9000.0
                                        v0 = v19
                                        v0 = v0.si
                                        v30 = v0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 62000.0
                                        v0 = v19
                                        v0 = v0.mo
                                        v30 = v0
                                        v36 = 0.5
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 9000.0
                                        v0 = v19
                                        v0 = v0.ni
                                        v30 = v0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 9000.0
                                        v0 = v19
                                        v0 = v0.cu
                                        v30 = v0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 8000.0
                                        v0 = v19
                                        v0 = v0.cr
                                        v30 = v0
                                        v36 = 0.9
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 158000.0
                                        v0 = v19
                                        v0 = v0.nb
                                        v30 = v0
                                        v36 = 0.3
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 0.0
                                        v0 = v19
                                        v0 = v0.v
                                        v30 = v0
                                        v36 = 1.0
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v20 = 82128.0
                                        v0 = v19
                                        v0 = v0.ti
                                        v30 = v0
                                        v36 = 0.401
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        _res = math.exp(v12)
                                        v174 = _res
                                        pc = 8686; continue
                                    elif pc == 8686:
                                        v128 = 1
                                        pc = 8688; continue
                                    elif pc == 8688:
                                        v0 = v128
                                        v1 = v132
                                        if v0 > v1: pc = 9782; continue
                                        pc = 8694; continue
                                    elif pc == 8694:
                                        v0 = v65
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v66
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v0 = v67
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 9060; continue
                                        pc = 8746; continue
                                    elif pc == 8746:
                                        if v146 != 0: pc = 8903; continue
                                        pc = 8748; continue
                                else:
                                    if pc == 8748:
                                        v0 = v128
                                        _res = v4.get(v0)
                                        v5 = _res
                                        _res = bool(v5)
                                        v5 = _res
                                        if v5 == 0: pc = 9083; continue
                                        pc = 8762; continue
                                    elif pc == 8762:
                                        v12 = 6.679787671999999e-06
                                        v12 = v26 / v12
                                        v5 = 6
                                        v16 = v14[v5]
                                        v20 = 3.0
                                        v16 = v16 * v20
                                        v20 = 7.0449995044e-06
                                        v16 = v16 / v20
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 9068; continue
                                        pc = 8787; continue
                                    elif pc == 8787:
                                        v12 = 6.679787671999999e-06
                                        v12 = v26 / v12
                                        v16 = 6.679787671999999e-06
                                        v16 = v28 / v16
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 9068; continue
                                        pc = 8805; continue
                                    elif pc == 8805:
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 9068; continue
                                        pc = 8825; continue
                                    elif pc == 8825:
                                        v25 = 0
                                        v30 = v6
                                        _res = Phys.diffCGrow(v25, v26, v28, v30, v32)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v16 = v26 / v16
                                        v20 = 6.679787671999999e-06
                                        v20 = v28 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v16 = 6.679787671999999e-06
                                        v16 = v26 / v16
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 8903; continue
                            else:
                                if pc < 9064:
                                    if pc == 8903:
                                        if v146 == 0: pc = 8965; continue
                                        pc = 8905; continue
                                    elif pc == 8905:
                                        v12 = 12000.0
                                        v12 = v12 * v174
                                        v16 = 1e-06
                                        v12 = v12 * v16
                                        v16 = -16237.67139764253
                                        v16 = v16 / v6
                                        v20 = -39.4
                                        v20 = v20 * v28
                                        _res = math.exp(v20)
                                        v20 = _res
                                        v16 = v16 * v20
                                        _res = math.exp(v16)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v5 = 0
                                        v16 = v87[v5]
                                        _res = abs(v16)
                                        v16 = _res
                                        v12 = v12 * v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 8965; continue
                                    elif pc == 8965:
                                        v0 = v65
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v66
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v0 = v67
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 9060; continue
                                        pc = 9017; continue
                                    elif pc == 9017:
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v12 = v12 + v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 9060; continue
                                    elif pc == 9060:
                                        v128 = v128 + 1
                                        pc = 8688; continue
                                else:
                                    if pc == 9064:
                                        v174 = 0.0
                                        pc = 8686; continue
                                    elif pc == 9068:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 8903; continue
                                    elif pc == 9083:
                                        v186 = v26
                                        v188 = v28
                                        pc = 9087; continue
                                    elif pc == 9087:
                                        v12 = 0.5
                                        v16 = v186 + v188
                                        v34 = v12 * v16
                                        v33 = 0
                                        v36 = v28
                                        v38 = v6
                                        v40 = v32
                                        _res = Phys.diffCGrow(v33, v34, v36, v38, v40)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v16 = v34 / v16
                                        v20 = 6.679787671999999e-06
                                        v20 = v28 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v16 = 6.679787671999999e-06
                                        v16 = v34 / v16
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 20.0
                                        v16 = v16 * v174
                                        v20 = -16237.67139764253
                                        v20 = v20 / v6
                                        v30 = -39.4
                                        v5 = 6
                                        v36 = v14[v5]
                                        v38 = 0.34
                                        v5 = 6
                                        v42 = v14[v5]
                                        v42 = v34 - v42
                                        v38 = v38 * v42
                                        v36 = v36 + v38
                                        v30 = v30 * v36
                                        _res = math.exp(v30)
                                        v30 = _res
                                        v20 = v20 * v30
                                        _res = math.exp(v20)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v20 = 6.679787671999999e-06
                                        v20 = v26 / v20
                                        v30 = 6.679787671999999e-06
                                        v30 = v34 / v30
                                        v20 = v20 - v30
                                        v16 = v16 * v20
                                        v122 = v12 - v16
                                        v12 = 0.0
                                        v5 = (1 if v122 > v12 else (-1 if v122 < v12 else 0))
                                        if v5 != 0: pc = 9753; continue
                                        pc = 9237; continue
                                    elif pc == 9237:
                                        v188 = v34
                                        v186 = v34
                                        pc = 9241; continue
                                    elif pc == 9241:
                                        v12 = v186 - v188
                                        _res = abs(v12)
                                        v12 = _res
                                        v16 = 2.0
                                        v12 = v12 * v16
                                        v16 = v186 + v188
                                        v12 = v12 / v16
                                        v16 = 0.001
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 > 0: pc = 9087; continue
                                        pc = 9264; continue
                        else:
                            if pc < 9759:
                                if pc < 9515:
                                    if pc == 9264:
                                        v12 = 0.5
                                        v16 = v186 + v188
                                        v12 = v12 * v16
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 - v16
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 0.1
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 9467; continue
                                        pc = 9311; continue
                                    elif pc == 9311:
                                        v34 = v28
                                        pc = 9313; continue
                                    elif pc == 9313:
                                        v12 = 100.0
                                        v12 = v34 / v12
                                        v34 = v34 + v12
                                        v33 = 0
                                        v36 = v28
                                        v38 = v6
                                        v40 = v32
                                        _res = Phys.diffCGrow(v33, v34, v36, v38, v40)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v16 = v34 / v16
                                        v20 = 6.679787671999999e-06
                                        v20 = v28 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v16 = 6.679787671999999e-06
                                        v16 = v34 / v16
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 20.0
                                        v16 = v16 * v174
                                        v20 = -16237.67139764253
                                        v20 = v20 / v6
                                        v30 = -39.4
                                        v5 = 6
                                        v36 = v14[v5]
                                        v38 = 0.34
                                        v5 = 6
                                        v42 = v14[v5]
                                        v42 = v34 - v42
                                        v38 = v38 * v42
                                        v36 = v36 + v38
                                        v30 = v30 * v36
                                        _res = math.exp(v30)
                                        v30 = _res
                                        v20 = v20 * v30
                                        _res = math.exp(v20)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v20 = 6.679787671999999e-06
                                        v20 = v26 / v20
                                        v30 = 6.679787671999999e-06
                                        v30 = v34 / v30
                                        v20 = v20 - v30
                                        v16 = v16 * v20
                                        v122 = v12 - v16
                                        v12 = 0.0
                                        v5 = (1 if v122 > v12 else (-1 if v122 < v12 else 0))
                                        if v5 < 0: pc = 9313; continue
                                        pc = 9463; continue
                                    elif pc == 9463:
                                        v188 = v34
                                        v186 = v34
                                        pc = 9467; continue
                                    elif pc == 9467:
                                        v12 = 0.5
                                        v16 = v186 + v188
                                        v12 = v12 * v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v26 - v12
                                        _res = abs(v12)
                                        v12 = _res
                                        v12 = v12 / v26
                                        v16 = 0.001
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 9536; continue
                                        pc = 9515; continue
                                else:
                                    if pc == 9515:
                                        v5 = 1
                                        _res = bool(v5)
                                        v5 = _res
                                        v0 = v128
                                        _res = v4.set(v0, v5)
                                        _res = float(v26)
                                        v5 = _res
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 9536; continue
                                    elif pc == 9536:
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v12 = v12 / v16
                                        v5 = 6
                                        v16 = v14[v5]
                                        v20 = 3.0
                                        v16 = v16 * v20
                                        v20 = 7.0449995044e-06
                                        v16 = v16 / v20
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 9767; continue
                                        pc = 9575; continue
                                    elif pc == 9575:
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v12 = v12 / v16
                                        v16 = 6.679787671999999e-06
                                        v16 = v28 / v16
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 9767; continue
                                        pc = 9607; continue
                                    elif pc == 9607:
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 9767; continue
                                        pc = 9627; continue
                                    elif pc == 9627:
                                        v37 = 0
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v38 = _res
                                        v40 = v28
                                        v42 = v6
                                        v44 = v32
                                        _res = Phys.diffCGrow(v37, v38, v40, v42, v44)
                                        v12 = _res
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v20 = 6.679787671999999e-06
                                        v20 = v28 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v0 = v81
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 8903; continue
                                    elif pc == 9753:
                                        v12 = 0.0
                                        v5 = (1 if v122 > v12 else (-1 if v122 < v12 else 0))
                                        if v5 <= 0: pc = 9763; continue
                                        pc = 9759; continue
                            else:
                                if pc < 9794:
                                    if pc == 9759:
                                        v186 = v34
                                        pc = 9241; continue
                                    elif pc == 9763:
                                        v188 = v34
                                        pc = 9241; continue
                                    elif pc == 9767:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 8903; continue
                                    elif pc == 9782:
                                        v114 = 0.0
                                        v120 = 0.0
                                        v128 = 1
                                        pc = 9788; continue
                                    elif pc == 9788:
                                        v0 = v128
                                        v1 = v132
                                        if v0 > v1: pc = 9992; continue
                                        pc = 9794; continue
                                else:
                                    if pc == 9794:
                                        v0 = v86
                                        v12 = v0.dCur
                                        v16 = 1e-06
                                        v12 = v12 * v16
                                        v16 = 2.8
                                        v20 = 2.0
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v0 = v65
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v20 = 2.8
                                        v30 = 2.0
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v0 = v66
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v114 = v114 + v12
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 2.0
                                        v0 = v16
                                        _res = (v12 ** v0)
                                        v12 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v0 = v65
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v20 = 2.1
                                        v16 = v16 * v20
                                        v0 = v66
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v20 = _res
                                        v30 = 10.5
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v12 = v12 * v16
                                        v120 = v120 + v12
                                        v128 = v128 + 1
                                        pc = 9788; continue
                                    elif pc == 9992:
                                        v5 = 3
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 10052; continue
                                        pc = 9997; continue
                                    elif pc == 9997:
                                        v140 = 1.0
                                        pc = 9999; continue
                                    elif pc == 9999:
                                        v12 = 12.0
                                        v0 = v179
                                        v0 = v0.au
                                        v16 = v0
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v12 = v12 * v120
                                        v12 = v12 * v118
                                        v12 = v12 * v140
                                        v0 = v83
                                        v0.pf = v12
                                        v12 = 1.27
                                        v16 = 1.0
                                        v16 = v16 - v156
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v16 = v16 - v158
                                        v12 = v12 * v16
                                        v12 = v12 * v114
                                        v12 = v12 * v118
                                        v0 = v83
                                        v0.sAu = v12
                                        pc = 4791; continue
                                    elif pc == 10052:
                                        v12 = 0.0
                                        v5 = (1 if v156 > v12 else (-1 if v156 < v12 else 0))
                                        if v5 != 0: pc = 10061; continue
                                        pc = 10058; continue
                                    elif pc == 10058:
                                        v140 = 0.0
                                        pc = 9999; continue
                else:
                    if pc < 11345:
                        if pc < 10907:
                            if pc < 10573:
                                if pc < 10364:
                                    if pc == 10061:
                                        v12 = 19.0
                                        v0 = v179
                                        v0 = v0.pe
                                        v16 = v0
                                        v20 = 0.6666667
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 / v156
                                        v16 = 50.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 10122; continue
                                        pc = 10092; continue
                                    elif pc == 10092:
                                        v12 = -19.0
                                        v0 = v179
                                        v0 = v0.pe
                                        v16 = v0
                                        v20 = 0.6666667
                                        v0 = v16
                                        v2 = v20
                                        _res = (v0 ** v2)
                                        v16 = _res
                                        v12 = v12 * v16
                                        v12 = v12 / v156
                                        _res = math.exp(v12)
                                        v140 = _res
                                        pc = 9999; continue
                                    elif pc == 10122:
                                        v140 = 0.0
                                        pc = 9999; continue
                                    elif pc == 10125:
                                        v126 = 0.0
                                        pc = 4915; continue
                                    elif pc == 10129:
                                        v133 = v133 + 1
                                        _res = float(v28)
                                        v5 = _res
                                        v0 = v82
                                        _res = v0.add(v5)
                                        v12 = 20.0
                                        v16 = -0.06013952369497234
                                        v16 = v16 / v6
                                        v20 = 40000.0
                                        v30 = 94000.0
                                        v0 = v19
                                        v0 = v0.mn
                                        v36 = v0
                                        v38 = 0.31
                                        _res = (v36 ** v38)
                                        v36 = _res
                                        v30 = v30 * v36
                                        v20 = v20 + v30
                                        v30 = 9000.0
                                        v0 = v19
                                        v0 = v0.si
                                        v36 = v0
                                        v38 = 1.0
                                        _res = (v36 ** v38)
                                        v36 = _res
                                        v30 = v30 * v36
                                        v20 = v20 + v30
                                        v30 = 62000.0
                                        v0 = v19
                                        v0 = v0.mo
                                        v36 = v0
                                        v38 = 0.5
                                        _res = (v36 ** v38)
                                        v36 = _res
                                        v30 = v30 * v36
                                        v20 = v20 + v30
                                        v30 = 9000.0
                                        v0 = v19
                                        v0 = v0.ni
                                        v36 = v0
                                        v38 = 1.0
                                        _res = (v36 ** v38)
                                        v36 = _res
                                        v30 = v30 * v36
                                        v20 = v20 + v30
                                        v30 = 9000.0
                                        v0 = v19
                                        v0 = v0.cu
                                        v36 = v0
                                        v38 = 1.0
                                        _res = (v36 ** v38)
                                        v36 = _res
                                        v30 = v30 * v36
                                        v20 = v20 + v30
                                        v30 = 8000.0
                                        v0 = v19
                                        v0 = v0.cr
                                        v36 = v0
                                        v38 = 0.9
                                        _res = (v36 ** v38)
                                        v36 = _res
                                        v30 = v30 * v36
                                        v20 = v20 + v30
                                        v30 = 158000.0
                                        v0 = v19
                                        v0 = v0.nb
                                        v36 = v0
                                        v38 = 0.3
                                        _res = (v36 ** v38)
                                        v36 = _res
                                        v30 = v30 * v36
                                        v20 = v20 + v30
                                        v30 = 0.0
                                        v0 = v19
                                        v0 = v0.v
                                        v36 = v0
                                        v38 = 1.0
                                        _res = (v36 ** v38)
                                        v36 = _res
                                        v30 = v30 * v36
                                        v20 = v20 + v30
                                        v30 = 82128.0
                                        v0 = v19
                                        v0 = v0.ti
                                        v36 = v0
                                        v38 = 0.401
                                        _res = (v36 ** v38)
                                        v36 = _res
                                        v30 = v30 * v36
                                        v20 = v20 + v30
                                        v16 = v16 * v20
                                        _res = math.exp(v16)
                                        v16 = _res
                                        v174 = v12 * v16
                                        v186 = v26
                                        v188 = v28
                                        pc = 10364; continue
                                else:
                                    if pc == 10364:
                                        v12 = 0.5
                                        v16 = v186 + v188
                                        v34 = v12 * v16
                                        v37 = 0
                                        v38 = v34
                                        v42 = v6
                                        v44 = v32
                                        _res = Phys.diffCGrow(v37, v38, v40, v42, v44)
                                        v12 = _res
                                        v16 = 6.35
                                        v12 = v12 * v16
                                        v12 = v12 / v130
                                        v16 = 6.679787671999999e-06
                                        v16 = v34 / v16
                                        v20 = 6.679787671999999e-06
                                        v20 = v40 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v5 = 6
                                        v16 = v10[v5]
                                        v20 = 2.3218770430000003e-05
                                        v16 = v16 / v20
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v16 = -16237.67139764253
                                        v16 = v16 / v6
                                        v20 = -13.396
                                        v5 = 6
                                        v30 = v14[v5]
                                        v30 = v30 + v34
                                        v20 = v20 * v30
                                        _res = math.exp(v20)
                                        v20 = _res
                                        v16 = v16 * v20
                                        _res = math.exp(v16)
                                        v16 = _res
                                        v16 = v16 * v174
                                        v20 = 6.679787671999999e-06
                                        v20 = v26 / v20
                                        v30 = 6.679787671999999e-06
                                        v30 = v34 / v30
                                        v20 = v20 - v30
                                        v16 = v16 * v20
                                        v122 = v12 - v16
                                        v12 = 0.0
                                        v5 = (1 if v122 > v12 else (-1 if v122 < v12 else 0))
                                        if v5 != 0: pc = 10889; continue
                                        pc = 10494; continue
                                    elif pc == 10494:
                                        v188 = v34
                                        v186 = v34
                                        pc = 10498; continue
                                    elif pc == 10498:
                                        v12 = v186 - v188
                                        _res = abs(v12)
                                        v12 = _res
                                        v16 = 2.0
                                        v12 = v12 * v16
                                        v16 = v186 + v188
                                        v12 = v12 / v16
                                        v16 = 0.001
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 > 0: pc = 10364; continue
                                        pc = 10521; continue
                                    elif pc == 10521:
                                        v12 = 0.5
                                        v16 = v186 + v188
                                        v12 = v12 * v16
                                        v5 = v133 + -1
                                        v0 = v82
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 - v16
                                        v5 = v133 + -1
                                        v0 = v82
                                        _res = v0.get(v5)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 / v16
                                        v16 = 0.1
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 10709; continue
                                        pc = 10568; continue
                                    elif pc == 10568:
                                        v5 = 1
                                        v0 = v133
                                        if v0 == v5: pc = 10709; continue
                                        pc = 10573; continue
                            else:
                                if pc < 10770:
                                    if pc == 10573:
                                        v34 = v28
                                        pc = 10575; continue
                                    elif pc == 10575:
                                        v12 = 100.0
                                        v12 = v34 / v12
                                        v34 = v34 + v12
                                        v37 = 0
                                        v38 = v34
                                        v42 = v6
                                        v44 = v32
                                        _res = Phys.diffCGrow(v37, v38, v40, v42, v44)
                                        v12 = _res
                                        v16 = 6.35
                                        v12 = v12 * v16
                                        v12 = v12 / v130
                                        v16 = 6.679787671999999e-06
                                        v16 = v34 / v16
                                        v20 = 6.679787671999999e-06
                                        v20 = v40 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v5 = 6
                                        v16 = v10[v5]
                                        v20 = 2.3218770430000003e-05
                                        v16 = v16 / v20
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v12 = v12 / v16
                                        v16 = -16237.67139764253
                                        v16 = v16 / v6
                                        v20 = -13.396
                                        v5 = 6
                                        v30 = v14[v5]
                                        v30 = v30 + v34
                                        v20 = v20 * v30
                                        _res = math.exp(v20)
                                        v20 = _res
                                        v16 = v16 * v20
                                        _res = math.exp(v16)
                                        v16 = _res
                                        v16 = v16 * v174
                                        v20 = 6.679787671999999e-06
                                        v20 = v26 / v20
                                        v30 = 6.679787671999999e-06
                                        v30 = v34 / v30
                                        v20 = v20 - v30
                                        v16 = v16 * v20
                                        v122 = v12 - v16
                                        v12 = 0.0
                                        v5 = (1 if v122 > v12 else (-1 if v122 < v12 else 0))
                                        if v5 < 0: pc = 10575; continue
                                        pc = 10705; continue
                                    elif pc == 10705:
                                        v188 = v34
                                        v186 = v34
                                        pc = 10709; continue
                                    elif pc == 10709:
                                        v12 = 0.5
                                        v16 = v186 + v188
                                        v12 = v12 * v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v82
                                        v1 = v133
                                        _res = v0.set(v1, v5)
                                        v0 = v82
                                        v1 = v133
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v26 - v12
                                        _res = abs(v12)
                                        v12 = _res
                                        v12 = v12 / v26
                                        v16 = 0.001
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 10770; continue
                                        pc = 10757; continue
                                    elif pc == 10757:
                                        v125 = 1
                                        _res = float(v26)
                                        v5 = _res
                                        v0 = v82
                                        v1 = v133
                                        _res = v0.set(v1, v5)
                                        pc = 10770; continue
                                else:
                                    if pc == 10770:
                                        v0 = v82
                                        v1 = v133
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v16 = 6.679787671999999e-06
                                        v12 = v12 / v16
                                        v16 = 6.679787671999999e-06
                                        v16 = v40 / v16
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 10903; continue
                                        pc = 10802; continue
                                    elif pc == 10802:
                                        v37 = 0
                                        v12 = 0.5
                                        v16 = v186 + v188
                                        v38 = v12 * v16
                                        v42 = v6
                                        v44 = v32
                                        _res = Phys.diffCGrow(v37, v38, v40, v42, v44)
                                        v12 = _res
                                        v16 = 6.35
                                        v12 = v12 * v16
                                        v12 = v12 / v130
                                        v0 = v82
                                        v1 = v133
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v20 = 6.679787671999999e-06
                                        v16 = v16 / v20
                                        v20 = 6.679787671999999e-06
                                        v20 = v40 / v20
                                        v16 = v16 - v20
                                        v12 = v12 * v16
                                        v5 = 6
                                        v16 = v10[v5]
                                        v20 = 2.3218770430000003e-05
                                        v16 = v16 / v20
                                        v5 = 6
                                        v20 = v14[v5]
                                        v30 = 3.0
                                        v20 = v20 * v30
                                        v30 = 7.0449995044e-06
                                        v20 = v20 / v30
                                        v16 = v16 - v20
                                        v126 = v12 / v16
                                        pc = 4915; continue
                                    elif pc == 10889:
                                        v12 = 0.0
                                        v5 = (1 if v122 > v12 else (-1 if v122 < v12 else 0))
                                        if v5 <= 0: pc = 10899; continue
                                        pc = 10895; continue
                                    elif pc == 10895:
                                        v186 = v34
                                        pc = 10498; continue
                                    elif pc == 10899:
                                        v188 = v34
                                        pc = 10498; continue
                                    elif pc == 10903:
                                        v126 = 0.0
                                        pc = 4915; continue
                        else:
                            if pc < 10985:
                                if pc < 10963:
                                    if pc == 10907:
                                        v11 = 0
                                        v12 = v6
                                        v15 = v46
                                        v16 = v10
                                        _res = Phys.eDriveEnergy(v11, v12, v14, v15, v16)
                                        v96 = _res
                                        pc = 5123; continue
                                    elif pc == 10919:
                                        v100 = 1e+300
                                        pc = 5407; continue
                                    elif pc == 10926:
                                        v98 = 1e+300
                                        pc = 5482; continue
                                    elif pc == 10933:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v70
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        pc = 5914; continue
                                    elif pc == 10948:
                                        v12 = 0.0
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v73
                                        v1 = v129
                                        _res = v0.set(v1, v5)
                                        pc = 6153; continue
                                else:
                                    if pc == 10963:
                                        v134 = v164 / v166
                                        pc = 7000; continue
                                    elif pc == 10967:
                                        v134 = 1.0
                                        pc = 7000; continue
                                    elif pc == 10971:
                                        v178 = 1
                                        pc = 7016; continue
                                    elif pc == 10975:
                                        v5 = 0
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 11328; continue
                                        pc = 10980; continue
                                    elif pc == 10980:
                                        v5 = 1
                                        v5 = v160[v5]
                                        if v5 != 0: pc = 11328; continue
                                        pc = 10985; continue
                            else:
                                if pc < 11195:
                                    if pc == 10985:
                                        v5 = 0
                                        v5 = v124[v5]
                                        if v5 != 0: pc = 11328; continue
                                        pc = 10990; continue
                                    elif pc == 10990:
                                        v9 = 0
                                        v5 = 0
                                        v12 = v149[v5]
                                        v0 = v65
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 - v16
                                        v149[v9] = v12
                                        v9 = 1
                                        v5 = 1
                                        v12 = v149[v5]
                                        v0 = v66
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 - v16
                                        v149[v9] = v12
                                        v9 = 2
                                        v5 = 2
                                        v12 = v149[v5]
                                        v0 = v67
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 - v16
                                        v149[v9] = v12
                                        v0 = v58
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v12 * v118
                                        v92 = v92 - v12
                                        v0 = v57
                                        v1 = v132
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v12 = v12 * v118
                                        v90 = v90 - v12
                                        v128 = 1
                                        pc = 11094; continue
                                    elif pc == 11094:
                                        v0 = v128
                                        v1 = v132
                                        if v0 > v1: pc = 11198; continue
                                        pc = 11100; continue
                                    elif pc == 11100:
                                        v0 = v56
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v59
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v0 = v64
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 11195; continue
                                        pc = 11152; continue
                                    elif pc == 11152:
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v12 = v12 - v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 11195; continue
                                else:
                                    if pc == 11195:
                                        v128 = v128 + 1
                                        pc = 11094; continue
                                    elif pc == 11198:
                                        _res = v80.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v80
                                        _res = v0.remove(v5)
                                        _res = v49.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v49
                                        _res = v0.remove(v5)
                                        _res = v81.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v81
                                        _res = v0.remove(v5)
                                        _res = v56.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v56
                                        _res = v0.remove(v5)
                                        _res = v58.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v58
                                        _res = v0.remove(v5)
                                        _res = v57.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v57
                                        _res = v0.remove(v5)
                                        _res = v59.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v59
                                        _res = v0.remove(v5)
                                        _res = v64.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v64
                                        _res = v0.remove(v5)
                                        _res = v65.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v65
                                        _res = v0.remove(v5)
                                        _res = v66.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v66
                                        _res = v0.remove(v5)
                                        _res = v67.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v67
                                        _res = v0.remove(v5)
                                        _res = v4.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        _res = v4.remove(v5)
                                        pc = 11328; continue
                                    elif pc == 11328:
                                        v5 = 0
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 11449; continue
                                        pc = 11333; continue
                                    elif pc == 11333:
                                        v5 = 1
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 11449; continue
                                        pc = 11338; continue
                                    elif pc == 11338:
                                        v5 = 0
                                        v5 = v124[v5]
                                        if v5 != 0: pc = 11449; continue
                                        pc = 11343; continue
                                    elif pc == 11343:
                                        v128 = 1
                                        pc = 11345; continue
                    else:
                        if pc < 12508:
                            if pc < 12091:
                                if pc < 11454:
                                    if pc == 11345:
                                        v0 = v128
                                        v1 = v132
                                        if v0 > v1: pc = 11449; continue
                                        pc = 11351; continue
                                    elif pc == 11351:
                                        v0 = v56
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v59
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v0 = v64
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 <= 0: pc = 11446; continue
                                        pc = 11403; continue
                                    elif pc == 11403:
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v49
                                        v1 = v128
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v16 = v16 * v118
                                        v12 = v12 - v16
                                        _res = float(v12)
                                        v5 = _res
                                        v0 = v80
                                        v1 = v128
                                        _res = v0.set(v1, v5)
                                        pc = 11446; continue
                                    elif pc == 11446:
                                        v128 = v128 + 1
                                        pc = 11345; continue
                                    elif pc == 11449:
                                        v5 = 4
                                        v5 = v160[v5]
                                        if v5 == 0: pc = 11643; continue
                                        pc = 11454; continue
                                else:
                                    if pc == 11454:
                                        v5 = 4
                                        v5 = v124[v5]
                                        if v5 != 0: pc = 11643; continue
                                        pc = 11459; continue
                                    elif pc == 11459:
                                        v0 = v68
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v12 = _res
                                        v0 = v69
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v0 = v70
                                        v1 = v129
                                        _res = v0.get(v1)
                                        v5 = _res
                                        _res = float(v5)
                                        v16 = _res
                                        v12 = v12 + v16
                                        v12 = v12 * v118
                                        v150 = v150 - v12
                                        _res = v68.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v68
                                        _res = v0.remove(v5)
                                        _res = v69.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v69
                                        _res = v0.remove(v5)
                                        _res = v70.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v70
                                        _res = v0.remove(v5)
                                        _res = v71.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v71
                                        _res = v0.remove(v5)
                                        _res = v72.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v72
                                        _res = v0.remove(v5)
                                        _res = v73.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v73
                                        _res = v0.remove(v5)
                                        _res = v74.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v74
                                        _res = v0.remove(v5)
                                        _res = v75.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v75
                                        _res = v0.remove(v5)
                                        _res = v76.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v76
                                        _res = v0.remove(v5)
                                        _res = v77.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v77
                                        _res = v0.remove(v5)
                                        _res = v78.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v78
                                        _res = v0.remove(v5)
                                        _res = v79.size()
                                        v5 = _res
                                        v5 = v5 + -1
                                        v0 = v79
                                        _res = v0.remove(v5)
                                        v129 = v129 + -1
                                        pc = 11643; continue
                                    elif pc == 11643:
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v12 = v162 + v176
                                        v0 = self
                                        _res = v0.initTemp(v5, v12)
                                        v12 = _res
                                        v16 = 273.15
                                        v6 = v12 + v16
                                        v12 = 2.0
                                        v118 = v118 / v12
                                        pc = 1294; continue
                                    elif pc == 11668:
                                        v162 = v162 + v116
                                        v0 = self
                                        v5 = v0.timeTemp
                                        v0 = self
                                        v1 = v162
                                        _res = v0.initTemp(v5, v1)
                                        v12 = _res
                                        v16 = 273.15
                                        v6 = v12 + v16
                                        pc = 1144; continue
                                    elif pc == 11691:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.c
                                        v5.c = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.mn
                                        v5.mn = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.si
                                        v5.si = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.cu
                                        v5.cu = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.ni
                                        v5.ni = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.mo
                                        v5.mo = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.cr
                                        v5.cr = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.al
                                        v5.al = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.nb
                                        v5.nb = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.v
                                        v5.v = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.ti
                                        v5.ti = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.n
                                        v5.n = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.b
                                        v5.b = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.s
                                        v5.s = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtIni
                                        v0 = self
                                        v9 = v0.wtIni
                                        v12 = v9.p
                                        v5.p = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.c
                                        v5.c = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.mn
                                        v5.mn = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.si
                                        v5.si = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.cu
                                        v5.cu = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.ni
                                        v5.ni = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.mo
                                        v5.mo = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.cr
                                        v5.cr = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.al
                                        v5.al = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.nb
                                        v5.nb = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.v
                                        v5.v = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.ti
                                        v5.ti = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.n
                                        v5.n = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.b
                                        v5.b = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.s
                                        v5.s = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.wtCur
                                        v0 = v182
                                        v12 = v0.p
                                        v5.p = v12
                                        v0 = v179
                                        v12 = v0.pf
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 12110; continue
                                        pc = 12091; continue
                            else:
                                if pc < 12142:
                                    if pc == 12091:
                                        v5 = 0
                                        v12 = v149[v5]
                                        v5 = 1
                                        v16 = v149[v5]
                                        v12 = v12 + v16
                                        v5 = 2
                                        v16 = v149[v5]
                                        v12 = v12 + v16
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 != 0: pc = 12704; continue
                                        pc = 12110; continue
                                    elif pc == 12110:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 0.0
                                        v5.d_alpha = v12
                                        pc = 12118; continue
                                    elif pc == 12118:
                                        v0 = v179
                                        v12 = v0.b
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 12134; continue
                                        pc = 12128; continue
                                    elif pc == 12128:
                                        v12 = 0.0
                                        v5 = (1 if v150 > v12 else (-1 if v150 < v12 else 0))
                                        if v5 != 0: pc = 12803; continue
                                        pc = 12134; continue
                                    elif pc == 12134:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 0.0
                                        v5.d_bainite = v12
                                        pc = 12142; continue
                                else:
                                    if pc == 12142:
                                        v0 = v179
                                        v12 = v0.au
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v16 = 1.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 12849; continue
                                        pc = 12156; continue
                                    elif pc == 12156:
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.pf
                                        v0 = v179
                                        v0 = v0.pf
                                        v16 = v0
                                        v20 = 1.0
                                        v0 = v179
                                        v0 = v0.au
                                        v30 = v0
                                        v20 = v20 - v30
                                        v16 = v16 / v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_PF = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.pe
                                        v0 = v179
                                        v0 = v0.pe
                                        v16 = v0
                                        v20 = 1.0
                                        v0 = v179
                                        v0 = v0.au
                                        v30 = v0
                                        v20 = v20 - v30
                                        v16 = v16 / v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_PE = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.bg
                                        v0 = v179
                                        v0 = v0.bg
                                        v16 = v0
                                        v20 = 1.0
                                        v0 = v179
                                        v0 = v0.au
                                        v30 = v0
                                        v20 = v20 - v30
                                        v16 = v16 / v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_GB = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.bu
                                        v0 = v179
                                        v0 = v0.bu
                                        v16 = v0
                                        v20 = 1.0
                                        v0 = v179
                                        v0 = v0.au
                                        v30 = v0
                                        v20 = v20 - v30
                                        v16 = v16 / v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_UB = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.ba
                                        v0 = v179
                                        v0 = v0.ba
                                        v16 = v0
                                        v20 = 1.0
                                        v0 = v179
                                        v0 = v0.au
                                        v30 = v0
                                        v20 = v20 - v30
                                        v16 = v16 / v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_AF = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.m
                                        v0 = v179
                                        v0 = v0.m
                                        v16 = v0
                                        v20 = 1.0
                                        v0 = v179
                                        v0 = v0.au
                                        v30 = v0
                                        v20 = v20 - v30
                                        v16 = v16 / v20
                                        v0 = v179
                                        v0 = v0.au
                                        v20 = v0
                                        v16 = v16 * v20
                                        v12 = v12 + v16
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_M = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 0.0
                                        v5.vFR_AU = v12
                                        pc = 12416; continue
                                    elif pc == 12416:
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = self
                                        v9 = v0.exportData
                                        v12 = v9.vFR_GB
                                        v0 = self
                                        v9 = v0.exportData
                                        v0 = v9.vFR_UB
                                        v16 = v0
                                        v12 = v12 + v16
                                        v0 = self
                                        v9 = v0.exportData
                                        v0 = v9.vFR_AF
                                        v16 = v0
                                        v12 = v12 + v16
                                        v5.vFR_B = v12
                                        v0 = v179
                                        v12 = v0.pf
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 12949; continue
                                        pc = 12458; continue
                                    elif pc == 12458:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 0
                                        v11 = 0
                                        v12 = v161[v11]
                                        v0 = v179
                                        v0 = v0.pf
                                        v16 = v0
                                        v12 = v12 / v16
                                        v5[v9] = v12
                                        pc = 12478; continue
                                    elif pc == 12478:
                                        v0 = v179
                                        v12 = v0.pe
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 12962; continue
                                        pc = 12488; continue
                                    elif pc == 12488:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 1
                                        v11 = 1
                                        v12 = v161[v11]
                                        v0 = v179
                                        v0 = v0.pe
                                        v16 = v0
                                        v12 = v12 / v16
                                        v5[v9] = v12
                                        pc = 12508; continue
                        else:
                            if pc < 12695:
                                if pc < 12578:
                                    if pc == 12508:
                                        v0 = v179
                                        v12 = v0.bg
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 12975; continue
                                        pc = 12518; continue
                                    elif pc == 12518:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 2
                                        v11 = 2
                                        v12 = v161[v11]
                                        v0 = v179
                                        v0 = v0.bg
                                        v16 = v0
                                        v12 = v12 / v16
                                        v5[v9] = v12
                                        pc = 12538; continue
                                    elif pc == 12538:
                                        v0 = v179
                                        v12 = v0.bu
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 12988; continue
                                        pc = 12548; continue
                                    elif pc == 12548:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 3
                                        v11 = 3
                                        v12 = v161[v11]
                                        v0 = v179
                                        v0 = v0.bu
                                        v16 = v0
                                        v12 = v12 / v16
                                        v5[v9] = v12
                                        pc = 12568; continue
                                    elif pc == 12568:
                                        v0 = v179
                                        v12 = v0.ba
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 13001; continue
                                        pc = 12578; continue
                                else:
                                    if pc == 12578:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 4
                                        v11 = 4
                                        v12 = v161[v11]
                                        v0 = v179
                                        v0 = v0.ba
                                        v16 = v0
                                        v12 = v12 / v16
                                        v5[v9] = v12
                                        pc = 12598; continue
                                    elif pc == 12598:
                                        v0 = v179
                                        v12 = v0.m
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 == 0: pc = 13014; continue
                                        pc = 12608; continue
                                    elif pc == 12608:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 5
                                        v11 = 5
                                        v12 = v161[v11]
                                        v0 = v179
                                        v0 = v0.m
                                        v16 = v0
                                        v12 = v12 / v16
                                        v5[v9] = v12
                                        pc = 12628; continue
                                    elif pc == 12628:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 0
                                        v12 = v5[v9]
                                        v16 = 273.15
                                        v12 = v12 + v16
                                        v0 = self
                                        v5 = v0.wtIni
                                        _res = CEquil.wcEquilFe_AuFe(v12, v5)
                                        v84 = _res
                                        v0 = self
                                        v5 = v0.wtIni
                                        v12 = v5.c
                                        v5 = (1 if v84 > v12 else (-1 if v84 < v12 else 0))
                                        if v5 <= 0: pc = 12670; continue
                                        pc = 12662; continue
                                    elif pc == 12662:
                                        v0 = self
                                        v5 = v0.wtIni
                                        v0 = v5.c
                                        v84 = v0
                                        pc = 12670; continue
                                    elif pc == 12670:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 0.006
                                        v12 = v84 - v12
                                        v5.cCem = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = v5.cCem
                                        v16 = 0.0
                                        v5 = (1 if v12 > v16 else (-1 if v12 < v16 else 0))
                                        if v5 >= 0: pc = 12703; continue
                                        pc = 12695; continue
                            else:
                                if pc < 12949:
                                    if pc == 12695:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 0.0
                                        v5.cCem = v12
                                        pc = 12703; continue
                                    elif pc == 12703:
                                        return
                                    elif pc == 12704:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 2.0
                                        v0 = v179
                                        v0 = v0.pf
                                        v16 = v0
                                        v12 = v12 * v16
                                        v16 = 3.0
                                        v12 = v12 / v16
                                        v16 = 32000.0
                                        v9 = 0
                                        v20 = v149[v9]
                                        v30 = 0.7
                                        v0 = v20
                                        v2 = v30
                                        _res = (v0 ** v2)
                                        v20 = _res
                                        v16 = v16 * v20
                                        v20 = 42000.0
                                        v9 = 1
                                        v30 = v149[v9]
                                        v36 = 0.7
                                        v0 = v30
                                        v2 = v36
                                        _res = (v0 ** v2)
                                        v30 = _res
                                        v20 = v20 * v30
                                        v16 = v16 + v20
                                        v9 = 2
                                        v20 = v149[v9]
                                        v16 = v16 + v20
                                        v12 = v12 / v16
                                        v16 = 0.33333333
                                        v0 = v16
                                        _res = (v12 ** v0)
                                        v12 = _res
                                        v16 = 1000000.0
                                        v12 = v12 * v16
                                        v16 = 1.5
                                        v12 = v12 * v16
                                        v5.d_alpha = v12
                                        pc = 12118; continue
                                    elif pc == 12803:
                                        v0 = self
                                        v5 = v0.exportData
                                        v12 = 2.0
                                        v0 = v179
                                        v0 = v0.b
                                        v16 = v0
                                        v12 = v12 * v16
                                        v16 = 3.0
                                        v12 = v12 / v16
                                        v12 = v12 / v150
                                        v16 = 0.33333333
                                        v0 = v16
                                        _res = (v12 ** v0)
                                        v12 = _res
                                        v16 = 1000000.0
                                        v12 = v12 * v16
                                        v16 = 1.5
                                        v12 = v12 * v16
                                        v5.d_bainite = v12
                                        pc = 12142; continue
                                    elif pc == 12849:
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.pf
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_PF = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.pe
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_PE = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.bg
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_GB = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.bu
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_UB = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.ba
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_AF = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.m
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_M = v12
                                        v0 = self
                                        v5 = v0.exportData
                                        v0 = v179
                                        v12 = v0.au
                                        v16 = 100.0
                                        v12 = v12 * v16
                                        v5.vFR_AU = v12
                                        pc = 12416; continue
                                else:
                                    if pc == 12949:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 0
                                        v12 = 0.0
                                        v5[v9] = v12
                                        pc = 12478; continue
                                    elif pc == 12962:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 1
                                        v12 = 0.0
                                        v5[v9] = v12
                                        pc = 12508; continue
                                    elif pc == 12975:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 2
                                        v12 = 0.0
                                        v5[v9] = v12
                                        pc = 12538; continue
                                    elif pc == 12988:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 3
                                        v12 = 0.0
                                        v5[v9] = v12
                                        pc = 12568; continue
                                    elif pc == 13001:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 4
                                        v12 = 0.0
                                        v5[v9] = v12
                                        pc = 12598; continue
                                    elif pc == 13014:
                                        v0 = self
                                        v5 = v0.exportData
                                        v5 = v5.tempInteg
                                        v9 = 5
                                        v12 = 0.0
                                        v5[v9] = v12
                                        pc = 12628; continue
    def get_d_alpha(self):
        pc = 0
        while True:
            if pc == 0:
                v0 = self.exportData
                v0 = v0.d_alpha
                v2 = 0.0
                v0 = (1 if v0 > v2 else (-1 if v0 < v2 else 0))
                if v0 != 0: pc = 13; continue
                pc = 10; continue
            elif pc == 10:
                v0 = -1.0
                pc = 12; continue
            elif pc == 12:
                return v0
            elif pc == 13:
                v0 = self.exportData
                v0 = v0.d_alpha
                pc = 12; continue
    def get_d_bainite(self):
        pc = 0
        while True:
            if pc == 0:
                v0 = self.exportData
                v0 = v0.d_bainite
                v2 = 0.0
                v0 = (1 if v0 > v2 else (-1 if v0 < v2 else 0))
                if v0 != 0: pc = 13; continue
                pc = 10; continue
            elif pc == 10:
                v0 = -1.0
                pc = 12; continue
            elif pc == 12:
                return v0
            elif pc == 13:
                v0 = self.exportData
                v0 = v0.d_bainite
                pc = 12; continue
    def get_elongationA10(self):
        v0 = self.exportData
        _res = MechProp.elongationA10(v0)
        v0 = _res
        return v0
    def get_elongationA4(self):
        v0 = self.exportData
        _res = MechProp.elongationA4(v0)
        v0 = _res
        return v0
    def get_elongationA5(self):
        v0 = self.exportData
        _res = MechProp.elongationA5(v0)
        v0 = _res
        return v0
    def get_hardnessHB(self):
        v0 = self.exportData
        _res = MechProp.hardnessHB(v0)
        v0 = _res
        return v0
    def get_hardnessHR(self):
        v0 = self.exportData
        _res = MechProp.hardnessHR(v0)
        v0 = _res
        return v0
    def get_hardnessHV(self):
        v0 = self.exportData
        _res = MechProp.hardnessHV(v0)
        v0 = _res
        return v0
    def get_kcv0(self):
        v0 = self.exportData
        _res = MechProp.kcv0(v0)
        v0 = _res
        return v0
    def get_kcv10(self):
        v0 = self.exportData
        _res = MechProp.kcv10(v0)
        v0 = _res
        return v0
    def get_kcv20(self):
        v0 = self.exportData
        _res = MechProp.kcv20(v0)
        v0 = _res
        return v0
    def get_kcv_10(self):
        v0 = self.exportData
        _res = MechProp.kcv_10(v0)
        v0 = _res
        return v0
    def get_kcv_20(self):
        v0 = self.exportData
        _res = MechProp.kcv_20(v0)
        v0 = _res
        return v0
    def get_kcv_30(self):
        v0 = self.exportData
        _res = MechProp.kcv_30(v0)
        v0 = _res
        return v0
    def get_kcv_40(self):
        v0 = self.exportData
        _res = MechProp.kcv_40(v0)
        v0 = _res
        return v0
    def get_kcv_50(self):
        v0 = self.exportData
        _res = MechProp.kcv_50(v0)
        v0 = _res
        return v0
    def get_kcv_60(self):
        v0 = self.exportData
        _res = MechProp.kcv_60(v0)
        v0 = _res
        return v0
    def get_kcv_70(self):
        v0 = self.exportData
        _res = MechProp.kcv_70(v0)
        v0 = _res
        return v0
    def get_tempB(self):
        v0 = self.exportData
        v0 = v0.tempB
        return v0
    def get_tempF(self):
        v0 = self.exportData
        v0 = v0.tempF
        return v0
    def get_tempFATT(self):
        v0 = self.exportData
        _res = MechProp.tempFATT(v0)
        v0 = _res
        return v0
    def get_tempM(self):
        v0 = self.exportData
        v0 = v0.tempM
        return v0
    def get_tempPF(self):
        v0 = self.exportData
        v0 = v0.tempPF
        return v0
    def get_tempPe(self):
        v0 = self.exportData
        v0 = v0.tempPE
        return v0
    def get_tensileStress(self):
        v0 = self.exportData
        _res = MechProp.tensileStress(v0)
        v0 = _res
        return v0
    def get_vFR_AF(self):
        v0 = self.exportData
        v0 = v0.vFR_AF
        return v0
    def get_vFR_AU(self):
        v0 = self.exportData
        v0 = v0.vFR_AU
        return v0
    def get_vFR_GB(self):
        v0 = self.exportData
        v0 = v0.vFR_GB
        return v0
    def get_vFR_M(self):
        v0 = self.exportData
        v0 = v0.vFR_M
        return v0
    def get_vFR_PE(self):
        v0 = self.exportData
        v0 = v0.vFR_PE
        return v0
    def get_vFR_PF(self):
        v0 = self.exportData
        v0 = v0.vFR_PF
        return v0
    def get_vFR_UB(self):
        v0 = self.exportData
        v0 = v0.vFR_UB
        return v0
    def get_yieldStress(self):
        v0 = self.exportData
        _res = MechProp.yieldStress(v0)
        v0 = _res
        return v0
    def get_ys_ts(self):
        v0 = self.exportData
        _res = MechProp.ys_ts(v0)
        v0 = _res
        return v0
    def set_cR(self, arg0):
        self.cR = arg0
        return
    def set_dAu(self, arg0):
        self.dAu = arg0
        return
    def set_timeTemp(self, arg0):
        self.timeTemp = arg0
        return
    def set_wtIni(self, arg0):
        v0 = Chem.__new__(Chem)
        v0._init_1(arg0)
        self.wtIni = v0
        return

class MechProp:
    def __init__(self):
        return
    @staticmethod
    def elongationA10(arg0):
        v0 = 0.758225905
        _res = MechProp.elongationA5(arg0)
        v2 = _res
        v0 = v0 * v2
        return v0
    @staticmethod
    def elongationA4(arg0):
        v0 = 1.148698355
        _res = MechProp.elongationA5(arg0)
        v2 = _res
        v0 = v0 * v2
        return v0
    @staticmethod
    def elongationA5(arg0):
        pc = 0
        while True:
            if pc < 731:
                if pc < 344:
                    if pc < 251:
                        if pc == 0:
                            v44 = -1.24
                            v46 = 83.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v48 = v0
                            v0 = v48
                            v0 = v0.si
                            v48 = v0
                            v46 = v46 * v48
                            v48 = 32.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v50 = v0
                            v0 = v50
                            v0 = v0.mn
                            v50 = v0
                            v48 = v48 * v50
                            v46 = v46 + v48
                            v48 = 15.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v50 = v0
                            v0 = v50
                            v0 = v0.ni
                            v50 = v0
                            v48 = v48 * v50
                            v46 = v46 + v48
                            v48 = 39.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v50 = v0
                            v0 = v50
                            v0 = v0.cu
                            v50 = v0
                            v48 = v48 * v50
                            v46 = v46 + v48
                            v48 = 11.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v50 = v0
                            v0 = v50
                            v0 = v0.mo
                            v50 = v0
                            v48 = v48 * v50
                            v46 = v46 + v48
                            v48 = 80.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v50 = v0
                            v0 = v50
                            v0 = v0.ti
                            v50 = v0
                            v48 = v48 * v50
                            v46 = v46 + v48
                            v48 = 675.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v50 = v0
                            v0 = v50
                            v0 = v0.p
                            v50 = v0
                            v48 = v48 * v50
                            v46 = v46 + v48
                            v48 = 30.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v50 = v0
                            v0 = v50
                            v0 = v0.al
                            v50 = v0
                            v48 = v48 * v50
                            v46 = v46 + v48
                            v48 = 5000.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v50 = v0
                            v0 = v50
                            v0 = v0.n
                            v50 = v0
                            v48 = v48 * v50
                            v46 = v46 + v48
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v4 = v44 * v46
                            v30 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 237; continue
                            pc = 199; continue
                        elif pc == 199:
                            v44 = -89.0
                            v0 = arg0
                            v0 = v0.d_alpha
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v30 = v44 / v46
                            pc = 237; continue
                        elif pc == 237:
                            v20 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 318; continue
                            pc = 251; continue
                    else:
                        if pc == 251:
                            v0 = arg0
                            v0 = v0.tempInteg
                            v44 = v0
                            v45 = 0
                            v44 = v44[v45]
                            v46 = 695.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 >= 0: pc = 318; continue
                            pc = 270; continue
                        elif pc == 270:
                            v44 = -6.0
                            v46 = 1.0
                            v48 = 0.01
                            v0 = arg0
                            v0 = v0.tempInteg
                            v50 = v0
                            v51 = 0
                            v50 = v50[v51]
                            v52 = 695.0
                            v50 = v50 - v52
                            v48 = v48 * v50
                            _res = math.exp(v48)
                            v48 = _res
                            v46 = v46 - v48
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v20 = v44 / v46
                            pc = 318; continue
                        elif pc == 318:
                            v28 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_PE
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 393; continue
                            pc = 332; continue
                        elif pc == 332:
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 100.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 393; continue
                            pc = 344; continue
                else:
                    if pc < 515:
                        if pc == 344:
                            v44 = 6.9
                            v46 = 12.6
                            v48 = 200.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v50 = v0
                            v51 = 1
                            v50 = v50[v51]
                            v48 = v48 / v50
                            _res = math.exp(v48)
                            v48 = _res
                            v46 = v46 * v48
                            v44 = v44 + v46
                            v0 = v44
                            v0 = -v0
                            v44 = v0
                            v0 = arg0
                            v0 = v0.vFR_PE
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v28 = v44 / v46
                            pc = 393; continue
                        elif pc == 393:
                            v14 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 501; continue
                            pc = 407; continue
                        elif pc == 407:
                            v44 = -2.43e-07
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 2
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 2
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v14 = v44 / v46
                            pc = 501; continue
                        elif pc == 501:
                            v16 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 609; continue
                            pc = 515; continue
                    else:
                        if pc == 515:
                            v44 = -1.8225e-07
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 3
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 3
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v16 = v44 / v46
                            pc = 609; continue
                        elif pc == 609:
                            v12 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 717; continue
                            pc = 623; continue
                        elif pc == 623:
                            v44 = -2.43e-07
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 4
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 4
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v12 = v44 / v46
                            pc = 717; continue
                        elif pc == 717:
                            v18 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_M
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 825; continue
                            pc = 731; continue
            else:
                if pc < 947:
                    if pc < 851:
                        if pc == 731:
                            v44 = -9.72e-07
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 5
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 5
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_M
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v18 = v44 / v46
                            pc = 825; continue
                        elif pc == 825:
                            v8 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 886; continue
                            pc = 839; continue
                        elif pc == 839:
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 100.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 886; continue
                            pc = 851; continue
                    else:
                        if pc == 851:
                            v44 = -40.0
                            v0 = arg0
                            v0 = v0.d_bainite
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v8 = v44 / v46
                            pc = 886; continue
                        elif pc == 886:
                            v10 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 947; continue
                            pc = 900; continue
                        elif pc == 900:
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 100.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 947; continue
                            pc = 912; continue
                        elif pc == 912:
                            v44 = -40.0
                            v0 = arg0
                            v0 = v0.d_bainite
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v10 = v44 / v46
                            pc = 947; continue
                else:
                    if pc < 1051:
                        if pc == 947:
                            v6 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 1008; continue
                            pc = 961; continue
                        elif pc == 961:
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 100.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 1008; continue
                            pc = 973; continue
                        elif pc == 973:
                            v44 = -40.0
                            v0 = arg0
                            v0 = v0.d_bainite
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v6 = v44 / v46
                            pc = 1008; continue
                        elif pc == 1008:
                            v26 = 0.0
                            v32 = 0.0
                            v38 = 0.0
                            v34 = 0.0
                            v44 = 0.2933
                            v0 = arg0
                            v0 = v0.wtIni
                            v46 = v0
                            v0 = v46
                            v0 = v0.ti
                            v46 = v0
                            v40 = v44 * v46
                            v0 = arg0
                            v0 = v0.wtIni
                            v44 = v0
                            v0 = v44
                            v0 = v0.n
                            v44 = v0
                            v44 = (1 if v40 > v44 else (-1 if v40 < v44 else 0))
                            if v44 <= 0: pc = 1063; continue
                            pc = 1051; continue
                    else:
                        if pc == 1051:
                            v0 = arg0
                            v0 = v0.wtIni
                            v44 = v0
                            v0 = v44
                            v0 = v0.n
                            v40 = v0
                            pc = 1063; continue
                        elif pc == 1063:
                            v44 = 0.0
                            v46 = 1.0
                            v0 = v40
                            v2 = v46
                            _res = (v0 ** v2)
                            v46 = _res
                            v36 = v44 * v46
                            v44 = 1.0
                            v46 = 1.3
                            v0 = arg0
                            v0 = v0.wtCur
                            v48 = v0
                            v0 = v48
                            v0 = v0.s
                            v48 = v0
                            v50 = 0.8
                            _res = (v48 ** v50)
                            v48 = _res
                            v46 = v46 * v48
                            v24 = v44 - v46
                            v22 = 1.0
                            v44 = 52.0
                            v44 = v44 + v4
                            v44 = v44 + v30
                            v44 = v44 + v20
                            v44 = v44 + v28
                            v44 = v44 + v14
                            v44 = v44 + v16
                            v44 = v44 + v12
                            v44 = v44 + v18
                            v46 = 2.0
                            v0 = v32
                            v2 = v46
                            _res = (v0 ** v2)
                            v46 = _res
                            v48 = 2.0
                            v0 = v38
                            v2 = v48
                            _res = (v0 ** v2)
                            v48 = _res
                            v46 = v46 + v48
                            v48 = 2.0
                            v0 = v34
                            v2 = v48
                            _res = (v0 ** v2)
                            v48 = _res
                            v46 = v46 + v48
                            v48 = 2.0
                            v0 = v36
                            v2 = v48
                            _res = (v0 ** v2)
                            v48 = _res
                            v46 = v46 + v48
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 - v46
                            v44 = v44 + v8
                            v44 = v44 + v10
                            v44 = v44 + v6
                            v44 = v44 + v26
                            v44 = v44 * v22
                            v42 = v44 * v24
                            v44 = 10.0
                            v44 = (1 if v42 > v44 else (-1 if v42 < v44 else 0))
                            if v44 >= 0: pc = 1203; continue
                            pc = 1201; continue
                        elif pc == 1201:
                            v42 = 10.0
                            pc = 1203; continue
                        elif pc == 1203:
                            return v42
    @staticmethod
    def hardnessHB(arg0):
        v0 = 0.28169
        _res = MechProp.tensileStress(arg0)
        v2 = _res
        v0 = v0 * v2
        return v0
    @staticmethod
    def hardnessHR(arg0):
        v0 = 120.0
        v2 = 128.46
        v4 = 0.99385
        _res = MechProp.hardnessHB(arg0)
        v6 = _res
        _res = (v4 ** v6)
        v4 = _res
        v2 = v2 * v4
        v0 = v0 - v2
        return v0
    @staticmethod
    def hardnessHV(arg0):
        pc = 0
        while True:
            if pc == 0:
                _res = MechProp.hardnessHB(arg0)
                v0 = _res
                v4 = 0.79679
                v6 = 1.04722
                _res = (v0 ** v6)
                v6 = _res
                v2 = v4 * v6
                v4 = (1 if v2 > v0 else (-1 if v2 < v0 else 0))
                if v4 <= 0: pc = 25; continue
                pc = 24; continue
            elif pc == 24:
                return v2
            elif pc == 25:
                v2 = v0
                pc = 24; continue
    @staticmethod
    def kcv(arg0, arg1):
        pc = 0
        while True:
            if pc < 342:
                if pc < 168:
                    if pc == 0:
                        v50 = 0.2933
                        v0 = arg0
                        v0 = v0.wtIni
                        v52 = v0
                        v0 = v52
                        v0 = v0.ti
                        v52 = v0
                        v46 = v50 * v52
                        v0 = arg0
                        v0 = v0.wtIni
                        v50 = v0
                        v0 = v50
                        v0 = v0.n
                        v50 = v0
                        v50 = (1 if v46 > v50 else (-1 if v46 < v50 else 0))
                        if v50 <= 0: pc = 47; continue
                        pc = 35; continue
                    elif pc == 35:
                        v0 = arg0
                        v0 = v0.wtIni
                        v50 = v0
                        v0 = v50
                        v0 = v0.n
                        v46 = v0
                        pc = 47; continue
                    elif pc == 47:
                        v50 = 301.0
                        v52 = 5.0
                        v0 = arg0
                        v0 = v0.wtCur
                        v54 = v0
                        v0 = v54
                        v0 = v0.mn
                        v54 = v0
                        v52 = v52 * v54
                        v50 = v50 + v52
                        v52 = 56.0
                        v0 = arg0
                        v0 = v0.wtCur
                        v54 = v0
                        v0 = v54
                        v0 = v0.si
                        v54 = v0
                        v52 = v52 * v54
                        v50 = v50 - v52
                        v52 = 4800.0
                        v0 = arg0
                        v0 = v0.wtCur
                        v54 = v0
                        v0 = v54
                        v0 = v0.n
                        v54 = v0
                        v52 = v52 * v54
                        v4 = v50 - v52
                        v34 = 0.0
                        v50 = -435.0
                        v0 = arg0
                        v0 = v0.vFR_PE
                        v52 = v0
                        v50 = v50 * v52
                        v52 = 100.0
                        v32 = v50 / v52
                        v20 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_GB
                        v50 = v0
                        v52 = 0.0
                        v50 = (1 if v50 > v52 else (-1 if v50 < v52 else 0))
                        if v50 == 0: pc = 168; continue
                        pc = 142; continue
                    elif pc == 142:
                        v0 = arg0
                        v0 = v0.vFR_PF
                        v50 = v0
                        v52 = 100.0
                        v50 = (1 if v50 > v52 else (-1 if v50 < v52 else 0))
                        if v50 == 0: pc = 168; continue
                        pc = 154; continue
                    elif pc == 154:
                        v50 = 58.0
                        v0 = arg0
                        v0 = v0.vFR_GB
                        v52 = v0
                        v50 = v50 * v52
                        v52 = 100.0
                        v20 = v50 / v52
                        pc = 168; continue
                else:
                    if pc == 168:
                        v8 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_UB
                        v50 = v0
                        v52 = 0.0
                        v50 = (1 if v50 > v52 else (-1 if v50 < v52 else 0))
                        if v50 == 0: pc = 208; continue
                        pc = 182; continue
                    elif pc == 182:
                        v0 = arg0
                        v0 = v0.vFR_PF
                        v50 = v0
                        v52 = 100.0
                        v50 = (1 if v50 > v52 else (-1 if v50 < v52 else 0))
                        if v50 == 0: pc = 208; continue
                        pc = 194; continue
                    elif pc == 194:
                        v50 = 40.0
                        v0 = arg0
                        v0 = v0.vFR_UB
                        v52 = v0
                        v50 = v50 * v52
                        v52 = 100.0
                        v8 = v50 / v52
                        pc = 208; continue
                    elif pc == 208:
                        v6 = 0.0
                        v50 = -195.0
                        v0 = arg0
                        v0 = v0.vFR_M
                        v52 = v0
                        v50 = v50 * v52
                        v52 = 100.0
                        v26 = v50 / v52
                        v14 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_GB
                        v50 = v0
                        v52 = 0.0
                        v50 = (1 if v50 > v52 else (-1 if v50 < v52 else 0))
                        if v50 == 0: pc = 342; continue
                        pc = 241; continue
                    elif pc == 241:
                        v50 = -5.670000000000001
                        v52 = 10.0
                        v54 = 9.2848
                        v56 = 6880.73
                        v0 = arg0
                        v0 = v0.tempInteg
                        v58 = v0
                        v59 = 2
                        v58 = v58[v59]
                        v60 = 273.15
                        v58 = v58 + v60
                        v56 = v56 / v58
                        v54 = v54 + v56
                        v56 = 1780360.0
                        v0 = arg0
                        v0 = v0.tempInteg
                        v58 = v0
                        v59 = 2
                        v58 = v58[v59]
                        v60 = 273.15
                        v58 = v58 + v60
                        v60 = 2.0
                        _res = (v58 ** v60)
                        v58 = _res
                        v56 = v56 / v58
                        v54 = v54 - v56
                        _res = (v52 ** v54)
                        v52 = _res
                        v54 = 0.5
                        _res = (v52 ** v54)
                        v52 = _res
                        v50 = v50 * v52
                        v52 = 1e-06
                        v50 = v50 * v52
                        v0 = arg0
                        v0 = v0.vFR_GB
                        v52 = v0
                        v50 = v50 * v52
                        v52 = 100.0
                        v14 = v50 / v52
                        pc = 342; continue
            else:
                if pc < 586:
                    if pc == 342:
                        v12 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_UB
                        v50 = v0
                        v52 = 0.0
                        v50 = (1 if v50 > v52 else (-1 if v50 < v52 else 0))
                        if v50 == 0: pc = 457; continue
                        pc = 356; continue
                    elif pc == 356:
                        v50 = -3.8475
                        v52 = 10.0
                        v54 = 9.2848
                        v56 = 6880.73
                        v0 = arg0
                        v0 = v0.tempInteg
                        v58 = v0
                        v59 = 3
                        v58 = v58[v59]
                        v60 = 273.15
                        v58 = v58 + v60
                        v56 = v56 / v58
                        v54 = v54 + v56
                        v56 = 1780360.0
                        v0 = arg0
                        v0 = v0.tempInteg
                        v58 = v0
                        v59 = 3
                        v58 = v58[v59]
                        v60 = 273.15
                        v58 = v58 + v60
                        v60 = 2.0
                        _res = (v58 ** v60)
                        v58 = _res
                        v56 = v56 / v58
                        v54 = v54 - v56
                        _res = (v52 ** v54)
                        v52 = _res
                        v54 = 0.5
                        _res = (v52 ** v54)
                        v52 = _res
                        v50 = v50 * v52
                        v52 = 1e-06
                        v50 = v50 * v52
                        v0 = arg0
                        v0 = v0.vFR_UB
                        v52 = v0
                        v50 = v50 * v52
                        v52 = 100.0
                        v12 = v50 / v52
                        pc = 457; continue
                    elif pc == 457:
                        v10 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_AF
                        v50 = v0
                        v52 = 0.0
                        v50 = (1 if v50 > v52 else (-1 if v50 < v52 else 0))
                        if v50 == 0: pc = 572; continue
                        pc = 471; continue
                    elif pc == 471:
                        v50 = -4.05
                        v52 = 10.0
                        v54 = 9.2848
                        v56 = 6880.73
                        v0 = arg0
                        v0 = v0.tempInteg
                        v58 = v0
                        v59 = 4
                        v58 = v58[v59]
                        v60 = 273.15
                        v58 = v58 + v60
                        v56 = v56 / v58
                        v54 = v54 + v56
                        v56 = 1780360.0
                        v0 = arg0
                        v0 = v0.tempInteg
                        v58 = v0
                        v59 = 4
                        v58 = v58[v59]
                        v60 = 273.15
                        v58 = v58 + v60
                        v60 = 2.0
                        _res = (v58 ** v60)
                        v58 = _res
                        v56 = v56 / v58
                        v54 = v54 - v56
                        _res = (v52 ** v54)
                        v52 = _res
                        v54 = 0.5
                        _res = (v52 ** v54)
                        v52 = _res
                        v50 = v50 * v52
                        v52 = 1e-06
                        v50 = v50 * v52
                        v0 = arg0
                        v0 = v0.vFR_AF
                        v52 = v0
                        v50 = v50 * v52
                        v52 = 100.0
                        v10 = v50 / v52
                        pc = 572; continue
                    elif pc == 572:
                        v16 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_M
                        v50 = v0
                        v52 = 0.0
                        v50 = (1 if v50 > v52 else (-1 if v50 < v52 else 0))
                        if v50 == 0: pc = 687; continue
                        pc = 586; continue
                else:
                    if pc == 586:
                        v50 = -4.05
                        v52 = 10.0
                        v54 = 9.2848
                        v56 = 6880.73
                        v0 = arg0
                        v0 = v0.tempInteg
                        v58 = v0
                        v59 = 5
                        v58 = v58[v59]
                        v60 = 273.15
                        v58 = v58 + v60
                        v56 = v56 / v58
                        v54 = v54 + v56
                        v56 = 1780360.0
                        v0 = arg0
                        v0 = v0.tempInteg
                        v58 = v0
                        v59 = 5
                        v58 = v58[v59]
                        v60 = 273.15
                        v58 = v58 + v60
                        v60 = 2.0
                        _res = (v58 ** v60)
                        v58 = _res
                        v56 = v56 / v58
                        v54 = v54 - v56
                        _res = (v52 ** v54)
                        v52 = _res
                        v54 = 0.5
                        _res = (v52 ** v54)
                        v52 = _res
                        v50 = v50 * v52
                        v52 = 1e-06
                        v50 = v50 * v52
                        v0 = arg0
                        v0 = v0.vFR_M
                        v52 = v0
                        v50 = v50 * v52
                        v52 = 100.0
                        v16 = v50 / v52
                        pc = 687; continue
                    elif pc == 687:
                        v18 = 0.0
                        v28 = 0.0
                        v44 = 0.0
                        v38 = 0.0
                        v50 = -0.2
                        v52 = 900.0
                        v52 = v52 * v46
                        _res = math.exp(v52)
                        v52 = _res
                        v40 = v50 * v52
                        v50 = -56.0
                        v0 = arg0
                        v0 = v0.wtCur
                        v52 = v0
                        v0 = v52
                        v0 = v0.s
                        v52 = v0
                        v50 = v50 * v52
                        _res = math.exp(v50)
                        v36 = _res
                        v50 = -10.0
                        v0 = arg0
                        v0 = v0.wtCur
                        v52 = v0
                        v0 = v52
                        v0 = v0.p
                        v52 = v0
                        v50 = v50 * v52
                        _res = math.exp(v50)
                        v30 = _res
                        v22 = 1.5
                        v50 = v4 + v34
                        v50 = v50 + v32
                        v50 = v50 + v20
                        v50 = v50 + v8
                        v50 = v50 + v6
                        v50 = v50 + v14
                        v50 = v50 + v12
                        v50 = v50 + v10
                        v50 = v50 + v16
                        v50 = v50 + v26
                        v50 = v50 + v18
                        v50 = v50 + v28
                        v50 = v50 + v44
                        v50 = v50 + v38
                        v50 = v50 + v40
                        v50 = v50 * v36
                        v50 = v50 * v30
                        v42 = v50 * v22
                        v24 = 25.0
                        _res = MechProp.tempFATT(arg0)
                        v2 = _res
                        v48 = 0.0
                        v50 = 40.0
                        v50 = v2 - v50
                        v50 = (1 if arg1 > v50 else (-1 if arg1 < v50 else 0))
                        if v50 <= 0: pc = 838; continue
                        pc = 807; continue
                    elif pc == 807:
                        v50 = 1.0
                        v52 = -4.0
                        v54 = v2 - arg1
                        v56 = 100.0
                        v54 = v54 / v56
                        v56 = 0.4153311931
                        v54 = v54 - v56
                        v56 = 2.0
                        _res = (v54 ** v56)
                        v54 = _res
                        v52 = v52 * v54
                        _res = math.exp(v52)
                        v52 = _res
                        v48 = v50 - v52
                        pc = 838; continue
                    elif pc == 838:
                        v50 = (1 if v42 > v24 else (-1 if v42 < v24 else 0))
                        if v50 <= 0: pc = 852; continue
                        pc = 842; continue
                    elif pc == 842:
                        v50 = v48 * v42
                        v52 = 1.0
                        v52 = v52 - v48
                        v52 = v52 * v24
                        v24 = v50 + v52
                        pc = 852; continue
                    elif pc == 852:
                        return v24
    @staticmethod
    def kcv0(arg0):
        v0 = 0.0
        _res = MechProp.kcv(arg0, v0)
        v0 = _res
        return v0
    @staticmethod
    def kcv10(arg0):
        v0 = 10.0
        _res = MechProp.kcv(arg0, v0)
        v0 = _res
        return v0
    @staticmethod
    def kcv20(arg0):
        v0 = 20.0
        _res = MechProp.kcv(arg0, v0)
        v0 = _res
        return v0
    @staticmethod
    def kcv_10(arg0):
        v0 = -10.0
        _res = MechProp.kcv(arg0, v0)
        v0 = _res
        return v0
    @staticmethod
    def kcv_20(arg0):
        v0 = -20.0
        _res = MechProp.kcv(arg0, v0)
        v0 = _res
        return v0
    @staticmethod
    def kcv_30(arg0):
        v0 = -30.0
        _res = MechProp.kcv(arg0, v0)
        v0 = _res
        return v0
    @staticmethod
    def kcv_40(arg0):
        v0 = -40.0
        _res = MechProp.kcv(arg0, v0)
        v0 = _res
        return v0
    @staticmethod
    def kcv_50(arg0):
        v0 = -50.0
        _res = MechProp.kcv(arg0, v0)
        v0 = _res
        return v0
    @staticmethod
    def kcv_60(arg0):
        v0 = -60.0
        _res = MechProp.kcv(arg0, v0)
        v0 = _res
        return v0
    @staticmethod
    def kcv_70(arg0):
        v0 = -70.0
        _res = MechProp.kcv(arg0, v0)
        v0 = _res
        return v0
    @staticmethod
    def tempFATT(arg0):
        pc = 0
        while True:
            if pc < 280:
                if pc < 166:
                    if pc == 0:
                        v34 = 0.2933
                        v0 = arg0
                        v0 = v0.wtIni
                        v36 = v0
                        v0 = v36
                        v0 = v0.ti
                        v36 = v0
                        v32 = v34 * v36
                        v0 = arg0
                        v0 = v0.wtIni
                        v34 = v0
                        v0 = v34
                        v0 = v0.n
                        v34 = v0
                        v34 = (1 if v32 > v34 else (-1 if v32 < v34 else 0))
                        if v34 <= 0: pc = 47; continue
                        pc = 35; continue
                    elif pc == 35:
                        v0 = arg0
                        v0 = v0.wtIni
                        v34 = v0
                        v0 = v34
                        v0 = v0.n
                        v32 = v0
                        pc = 47; continue
                    elif pc == 47:
                        v34 = -100.0
                        v36 = 26.0
                        v0 = arg0
                        v0 = v0.wtCur
                        v38 = v0
                        v0 = v38
                        v0 = v0.si
                        v38 = v0
                        v36 = v36 * v38
                        v34 = v34 + v36
                        v36 = 9.0
                        v0 = arg0
                        v0 = v0.wtCur
                        v38 = v0
                        v0 = v38
                        v0 = v0.cr
                        v38 = v0
                        v36 = v36 * v38
                        v34 = v34 - v36
                        v36 = 9.0
                        v0 = arg0
                        v0 = v0.wtCur
                        v38 = v0
                        v0 = v38
                        v0 = v0.ni
                        v38 = v0
                        v36 = v36 * v38
                        v34 = v34 - v36
                        v36 = 3200.0
                        v0 = arg0
                        v0 = v0.wtCur
                        v38 = v0
                        v0 = v38
                        v0 = v0.n
                        v38 = v0
                        v36 = v36 * v38
                        v2 = v34 + v36
                        v22 = 0.0
                        v34 = 230.0
                        v0 = arg0
                        v0 = v0.vFR_PE
                        v36 = v0
                        v34 = v34 * v36
                        v36 = 100.0
                        v20 = v34 / v36
                        v14 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_GB
                        v34 = v0
                        v36 = 0.0
                        v34 = (1 if v34 > v36 else (-1 if v34 < v36 else 0))
                        if v34 == 0: pc = 226; continue
                        pc = 154; continue
                    elif pc == 154:
                        v0 = arg0
                        v0 = v0.vFR_PF
                        v34 = v0
                        v36 = 100.0
                        v34 = (1 if v34 > v36 else (-1 if v34 < v36 else 0))
                        if v34 == 0: pc = 226; continue
                        pc = 166; continue
                else:
                    if pc == 166:
                        v34 = 21.0
                        v0 = arg0
                        v0 = v0.vFR_GB
                        v36 = v0
                        v34 = v34 * v36
                        v36 = 100.0
                        v34 = v34 / v36
                        v36 = 1.0
                        v38 = 6.0
                        v0 = arg0
                        v0 = v0.wtIni
                        v40 = v0
                        v0 = v40
                        v0 = v0.c
                        v40 = v0
                        v38 = v38 * v40
                        v40 = 100.0
                        v0 = arg0
                        v0 = v0.vFR_PE
                        v42 = v0
                        v40 = v40 - v42
                        v38 = v38 * v40
                        v40 = 100.0
                        v0 = arg0
                        v0 = v0.vFR_PF
                        v42 = v0
                        v40 = v40 - v42
                        v38 = v38 / v40
                        v36 = v36 + v38
                        v14 = v34 * v36
                        pc = 226; continue
                    elif pc == 226:
                        v28 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_UB
                        v34 = v0
                        v36 = 0.0
                        v34 = (1 if v34 > v36 else (-1 if v34 < v36 else 0))
                        if v34 == 0: pc = 266; continue
                        pc = 240; continue
                    elif pc == 240:
                        v0 = arg0
                        v0 = v0.vFR_PF
                        v34 = v0
                        v36 = 100.0
                        v34 = (1 if v34 > v36 else (-1 if v34 < v36 else 0))
                        if v34 == 0: pc = 266; continue
                        pc = 252; continue
                    elif pc == 252:
                        v34 = 56.0
                        v0 = arg0
                        v0 = v0.vFR_UB
                        v36 = v0
                        v34 = v34 * v36
                        v36 = 100.0
                        v28 = v34 / v36
                        pc = 266; continue
                    elif pc == 266:
                        v4 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_AF
                        v34 = v0
                        v36 = 0.0
                        v34 = (1 if v34 > v36 else (-1 if v34 < v36 else 0))
                        if v34 == 0: pc = 309; continue
                        pc = 280; continue
            else:
                if pc < 360:
                    if pc == 280:
                        v0 = arg0
                        v0 = v0.vFR_PF
                        v34 = v0
                        v36 = 100.0
                        v34 = (1 if v34 > v36 else (-1 if v34 < v36 else 0))
                        if v34 == 0: pc = 309; continue
                        pc = 292; continue
                    elif pc == 292:
                        v34 = 90.0
                        v0 = arg0
                        v0 = v0.vFR_AF
                        v36 = v0
                        v34 = v34 * v36
                        v36 = 100.0
                        v4 = v34 / v36
                        pc = 309; continue
                    elif pc == 309:
                        v8 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_GB
                        v34 = v0
                        v36 = 0.0
                        v34 = (1 if v34 > v36 else (-1 if v34 < v36 else 0))
                        if v34 == 0: pc = 360; continue
                        pc = 323; continue
                    elif pc == 323:
                        v34 = 0.0
                        v36 = 1000.0
                        v0 = arg0
                        v0 = v0.tempInteg
                        v38 = v0
                        v39 = 2
                        v38 = v38[v39]
                        v36 = v36 / v38
                        _res = math.exp(v36)
                        v36 = _res
                        v34 = v34 * v36
                        v0 = arg0
                        v0 = v0.vFR_GB
                        v36 = v0
                        v34 = v34 * v36
                        v36 = 100.0
                        v8 = v34 / v36
                        pc = 360; continue
                else:
                    if pc == 360:
                        v10 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_UB
                        v34 = v0
                        v36 = 0.0
                        v34 = (1 if v34 > v36 else (-1 if v34 < v36 else 0))
                        if v34 == 0: pc = 411; continue
                        pc = 374; continue
                    elif pc == 374:
                        v34 = 0.0
                        v36 = 1000.0
                        v0 = arg0
                        v0 = v0.tempInteg
                        v38 = v0
                        v39 = 3
                        v38 = v38[v39]
                        v36 = v36 / v38
                        _res = math.exp(v36)
                        v36 = _res
                        v34 = v34 * v36
                        v0 = arg0
                        v0 = v0.vFR_UB
                        v36 = v0
                        v34 = v34 * v36
                        v36 = 100.0
                        v10 = v34 / v36
                        pc = 411; continue
                    elif pc == 411:
                        v6 = 0.0
                        v0 = arg0
                        v0 = v0.vFR_AF
                        v34 = v0
                        v36 = 0.0
                        v34 = (1 if v34 > v36 else (-1 if v34 < v36 else 0))
                        if v34 == 0: pc = 462; continue
                        pc = 425; continue
                    elif pc == 425:
                        v34 = 0.0
                        v36 = 1000.0
                        v0 = arg0
                        v0 = v0.tempInteg
                        v38 = v0
                        v39 = 4
                        v38 = v38[v39]
                        v36 = v36 / v38
                        _res = math.exp(v36)
                        v36 = _res
                        v34 = v34 * v36
                        v0 = arg0
                        v0 = v0.vFR_AF
                        v36 = v0
                        v34 = v34 * v36
                        v36 = 100.0
                        v6 = v34 / v36
                        pc = 462; continue
                    elif pc == 462:
                        v16 = 0.0
                        v34 = 0.05
                        v36 = 250.0
                        v0 = arg0
                        v0 = v0.cCem
                        v38 = v0
                        v36 = v36 * v38
                        _res = math.exp(v36)
                        v36 = _res
                        v34 = v34 * v36
                        v0 = arg0
                        v0 = v0.vFR_PF
                        v36 = v0
                        v34 = v34 * v36
                        v36 = 100.0
                        v12 = v34 / v36
                        v18 = 0.0
                        v30 = 0.0
                        v24 = 0.0
                        v34 = 0.008
                        v36 = 1000.0
                        v36 = v36 * v32
                        _res = math.exp(v36)
                        v36 = _res
                        v26 = v34 * v36
                        v34 = v2 + v22
                        v34 = v34 + v20
                        v34 = v34 + v14
                        v34 = v34 + v28
                        v34 = v34 + v4
                        v34 = v34 + v10
                        v34 = v34 + v10
                        v34 = v34 + v6
                        v34 = v34 + v16
                        v34 = v34 + v12
                        v34 = v34 + v18
                        v34 = v34 + v30
                        v34 = v34 + v24
                        v34 = v34 + v26
                        return v34
    @staticmethod
    def tensileStress(arg0):
        pc = 0
        while True:
            if pc < 818:
                if pc < 389:
                    if pc < 271:
                        if pc == 0:
                            v44 = 124.0
                            v46 = 1.0
                            v48 = 110.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v50 = v0
                            v0 = v50
                            v0 = v0.si
                            v50 = v0
                            v48 = v48 * v50
                            v50 = 58.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.mn
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 15.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.ni
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 39.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.cu
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 80.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.ti
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 11.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.mo
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 675.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.p
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 30.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.al
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 1800.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.n
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 1.0
                            _res = (v48 ** v50)
                            v48 = _res
                            v46 = v46 * v48
                            v8 = v44 + v46
                            v34 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 238; continue
                            pc = 200; continue
                        elif pc == 200:
                            v44 = 18.8
                            v0 = arg0
                            v0 = v0.d_alpha
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = -0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v34 = v44 / v46
                            pc = 238; continue
                        elif pc == 238:
                            v24 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 319; continue
                            pc = 252; continue
                        elif pc == 252:
                            v0 = arg0
                            v0 = v0.tempInteg
                            v44 = v0
                            v45 = 0
                            v44 = v44[v45]
                            v46 = 695.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 >= 0: pc = 319; continue
                            pc = 271; continue
                    else:
                        if pc == 271:
                            v44 = 0.0
                            v46 = 1.0
                            v48 = 0.01
                            v0 = arg0
                            v0 = v0.tempInteg
                            v50 = v0
                            v51 = 0
                            v50 = v50[v51]
                            v52 = 695.0
                            v50 = v50 - v52
                            v48 = v48 * v50
                            _res = math.exp(v48)
                            v48 = _res
                            v46 = v46 - v48
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v24 = v44 / v46
                            pc = 319; continue
                        elif pc == 319:
                            v32 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_PE
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 389; continue
                            pc = 333; continue
                        elif pc == 333:
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 100.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 1231; continue
                            pc = 345; continue
                        elif pc == 345:
                            v44 = 230.0
                            v46 = 345.0
                            v48 = 100.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v50 = v0
                            v51 = 1
                            v50 = v50[v51]
                            v48 = v48 / v50
                            _res = math.exp(v48)
                            v48 = _res
                            v46 = v46 * v48
                            v44 = v44 + v46
                            v0 = arg0
                            v0 = v0.vFR_PE
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v32 = v44 / v46
                            pc = 389; continue
                else:
                    if pc < 605:
                        if pc == 389:
                            v18 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 497; continue
                            pc = 403; continue
                        elif pc == 403:
                            v44 = 1.1137500000000001e-05
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 2
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 2
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v18 = v44 / v46
                            pc = 497; continue
                        elif pc == 497:
                            v20 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 605; continue
                            pc = 511; continue
                        elif pc == 511:
                            v44 = 1.1744999999999999e-05
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 3
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 3
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v20 = v44 / v46
                            pc = 605; continue
                    else:
                        if pc == 605:
                            v16 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 713; continue
                            pc = 619; continue
                        elif pc == 619:
                            v44 = 1.0124999999999999e-05
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 4
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 4
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v16 = v44 / v46
                            pc = 713; continue
                        elif pc == 713:
                            v22 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_M
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 818; continue
                            pc = 727; continue
                        elif pc == 727:
                            v44 = 0.0
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 5
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 5
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_M
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v22 = v44 / v46
                            pc = 818; continue
            else:
                if pc < 972:
                    if pc < 896:
                        if pc == 818:
                            v12 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 882; continue
                            pc = 832; continue
                        elif pc == 832:
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 100.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 882; continue
                            pc = 844; continue
                        elif pc == 844:
                            v44 = 0.0
                            v0 = arg0
                            v0 = v0.d_bainite
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = -0.3
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v12 = v44 / v46
                            pc = 882; continue
                        elif pc == 882:
                            v14 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 946; continue
                            pc = 896; continue
                    else:
                        if pc == 896:
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 100.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 946; continue
                            pc = 908; continue
                        elif pc == 908:
                            v44 = 0.0
                            v0 = arg0
                            v0 = v0.d_bainite
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = -0.3
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v14 = v44 / v46
                            pc = 946; continue
                        elif pc == 946:
                            v10 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 1010; continue
                            pc = 960; continue
                        elif pc == 960:
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 100.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 1010; continue
                            pc = 972; continue
                else:
                    if pc < 1053:
                        if pc == 972:
                            v44 = 0.0
                            v0 = arg0
                            v0 = v0.d_bainite
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = -0.3
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v10 = v44 / v46
                            pc = 1010; continue
                        elif pc == 1010:
                            v30 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_M
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 1053; continue
                            pc = 1024; continue
                        elif pc == 1024:
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 100.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 1053; continue
                            pc = 1036; continue
                        elif pc == 1036:
                            v44 = 1200.0
                            v0 = arg0
                            v0 = v0.vFR_M
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v30 = v44 / v46
                            pc = 1053; continue
                    else:
                        if pc == 1053:
                            v36 = 0.0
                            v42 = 0.0
                            v38 = 0.0
                            v44 = 0.2933
                            v0 = arg0
                            v0 = v0.wtIni
                            v46 = v0
                            v0 = v46
                            v0 = v0.ti
                            v46 = v0
                            v4 = v44 * v46
                            v0 = arg0
                            v0 = v0.wtIni
                            v44 = v0
                            v0 = v44
                            v0 = v0.n
                            v44 = v0
                            v44 = (1 if v4 > v44 else (-1 if v4 < v44 else 0))
                            if v44 <= 0: pc = 1104; continue
                            pc = 1094; continue
                        elif pc == 1094:
                            v0 = arg0
                            v0 = v0.wtIni
                            v44 = v0
                            v0 = v44
                            v4 = v0.n
                            pc = 1104; continue
                        elif pc == 1104:
                            v44 = 3000.0
                            v46 = 1.0
                            v0 = v46
                            _res = (v4 ** v0)
                            v46 = _res
                            v40 = v44 * v46
                            v44 = 1.0
                            v46 = 1.4
                            v0 = arg0
                            v0 = v0.wtCur
                            v48 = v0
                            v0 = v48
                            v0 = v0.s
                            v48 = v0
                            v50 = 1.0
                            _res = (v48 ** v50)
                            v48 = _res
                            v46 = v46 * v48
                            v28 = v44 - v46
                            v26 = 1.0
                            v44 = v8 + v34
                            v44 = v44 + v24
                            v44 = v44 + v32
                            v44 = v44 + v18
                            v44 = v44 + v20
                            v44 = v44 + v16
                            v44 = v44 + v22
                            v46 = 2.0
                            v0 = v36
                            v2 = v46
                            _res = (v0 ** v2)
                            v46 = _res
                            v48 = 2.0
                            v0 = v42
                            v2 = v48
                            _res = (v0 ** v2)
                            v48 = _res
                            v46 = v46 + v48
                            v48 = 2.0
                            v0 = v38
                            v2 = v48
                            _res = (v0 ** v2)
                            v48 = _res
                            v46 = v46 + v48
                            v48 = 2.0
                            v0 = v40
                            v2 = v48
                            _res = (v0 ** v2)
                            v48 = _res
                            v46 = v46 + v48
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 + v46
                            v44 = v44 + v12
                            v44 = v44 + v14
                            v44 = v44 + v10
                            v44 = v44 + v30
                            v44 = v44 * v26
                            v6 = v44 * v28
                            return v6
                        elif pc == 1231:
                            v32 = 0.0
                            pc = 389; continue
    @staticmethod
    def yieldStress(arg0):
        pc = 0
        while True:
            if pc < 716:
                if pc < 351:
                    if pc < 255:
                        if pc == 0:
                            v44 = 93.0
                            v46 = 1.0
                            v48 = 61.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v50 = v0
                            v0 = v50
                            v0 = v0.si
                            v50 = v0
                            v48 = v48 * v50
                            v50 = 52.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.mn
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 15.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.ni
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 39.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.cu
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 80.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.ti
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 11.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.mo
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 678.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.p
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 30.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.al
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 2600.0
                            v0 = arg0
                            v0 = v0.wtCur
                            v52 = v0
                            v0 = v52
                            v0 = v0.n
                            v52 = v0
                            v50 = v50 * v52
                            v48 = v48 + v50
                            v50 = 1.0
                            _res = (v48 ** v50)
                            v48 = _res
                            v46 = v46 * v48
                            v8 = v44 + v46
                            v34 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 241; continue
                            pc = 203; continue
                        elif pc == 203:
                            v44 = 17.6
                            v0 = arg0
                            v0 = v0.d_alpha
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = -0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v34 = v44 / v46
                            pc = 241; continue
                        elif pc == 241:
                            v24 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 325; continue
                            pc = 255; continue
                    else:
                        if pc == 255:
                            v0 = arg0
                            v0 = v0.tempInteg
                            v44 = v0
                            v45 = 0
                            v44 = v44[v45]
                            v46 = 695.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 >= 0: pc = 325; continue
                            pc = 274; continue
                        elif pc == 274:
                            v44 = 55.0
                            v46 = 1.0
                            v48 = 0.025
                            v0 = arg0
                            v0 = v0.tempInteg
                            v50 = v0
                            v51 = 0
                            v50 = v50[v51]
                            v52 = 695.0
                            v50 = v50 - v52
                            v48 = v48 * v50
                            _res = math.exp(v48)
                            v48 = _res
                            v46 = v46 - v48
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v24 = v44 / v46
                            pc = 325; continue
                        elif pc == 325:
                            v32 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_PE
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 392; continue
                            pc = 339; continue
                        elif pc == 339:
                            v0 = arg0
                            v0 = v0.vFR_PF
                            v44 = v0
                            v46 = 100.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 1100; continue
                            pc = 351; continue
                else:
                    if pc < 500:
                        if pc == 351:
                            v44 = 155.0
                            v46 = 160.0
                            v48 = 200.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v50 = v0
                            v51 = 1
                            v50 = v50[v51]
                            v48 = v48 / v50
                            _res = math.exp(v48)
                            v48 = _res
                            v46 = v46 * v48
                            v44 = v44 + v46
                            v0 = arg0
                            v0 = v0.vFR_PE
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v32 = v44 / v46
                            pc = 392; continue
                        elif pc == 392:
                            v18 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 500; continue
                            pc = 406; continue
                        elif pc == 406:
                            v44 = 1.07325e-05
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 2
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 2
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v18 = v44 / v46
                            pc = 500; continue
                    else:
                        if pc == 500:
                            v20 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 608; continue
                            pc = 514; continue
                        elif pc == 514:
                            v44 = 1.03275e-05
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 3
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 3
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v20 = v44 / v46
                            pc = 608; continue
                        elif pc == 608:
                            v16 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 716; continue
                            pc = 622; continue
                        elif pc == 622:
                            v44 = 6.075e-06
                            v46 = 10.0
                            v48 = 9.2848
                            v50 = 6880.73
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 4
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v50 = v50 / v52
                            v48 = v48 + v50
                            v50 = 1780360.0
                            v0 = arg0
                            v0 = v0.tempInteg
                            v52 = v0
                            v53 = 4
                            v52 = v52[v53]
                            v54 = 273.15
                            v52 = v52 + v54
                            v54 = 2.0
                            _res = (v52 ** v54)
                            v52 = _res
                            v50 = v50 / v52
                            v48 = v48 - v50
                            _res = (v46 ** v48)
                            v46 = _res
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v16 = v44 / v46
                            pc = 716; continue
            else:
                if pc < 850:
                    if pc < 746:
                        if pc == 716:
                            v22 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_M
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 732; continue
                            pc = 730; continue
                        elif pc == 730:
                            v22 = 0.0
                            pc = 732; continue
                        elif pc == 732:
                            v12 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 784; continue
                            pc = 746; continue
                    else:
                        if pc == 746:
                            v44 = 0.0
                            v0 = arg0
                            v0 = v0.d_bainite
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = -0.3
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_GB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v12 = v44 / v46
                            pc = 784; continue
                        elif pc == 784:
                            v14 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 836; continue
                            pc = 798; continue
                        elif pc == 798:
                            v44 = 0.0
                            v0 = arg0
                            v0 = v0.d_bainite
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = -0.3
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_UB
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v14 = v44 / v46
                            pc = 836; continue
                        elif pc == 836:
                            v10 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 888; continue
                            pc = 850; continue
                else:
                    if pc < 919:
                        if pc == 850:
                            v44 = 0.0
                            v0 = arg0
                            v0 = v0.d_bainite
                            v46 = v0
                            v48 = 1000.0
                            v46 = v46 / v48
                            v48 = -0.3
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 * v46
                            v0 = arg0
                            v0 = v0.vFR_AF
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v10 = v44 / v46
                            pc = 888; continue
                        elif pc == 888:
                            v30 = 0.0
                            v0 = arg0
                            v0 = v0.vFR_M
                            v44 = v0
                            v46 = 0.0
                            v44 = (1 if v44 > v46 else (-1 if v44 < v46 else 0))
                            if v44 == 0: pc = 919; continue
                            pc = 902; continue
                        elif pc == 902:
                            v44 = 1000.0
                            v0 = arg0
                            v0 = v0.vFR_M
                            v46 = v0
                            v44 = v44 * v46
                            v46 = 100.0
                            v30 = v44 / v46
                            pc = 919; continue
                    else:
                        if pc == 919:
                            v36 = 0.0
                            v42 = 0.0
                            v38 = 0.0
                            v44 = 0.2933
                            v0 = arg0
                            v0 = v0.wtIni
                            v46 = v0
                            v0 = v46
                            v0 = v0.ti
                            v46 = v0
                            v4 = v44 * v46
                            v0 = arg0
                            v0 = v0.wtIni
                            v44 = v0
                            v0 = v44
                            v0 = v0.n
                            v44 = v0
                            v44 = (1 if v4 > v44 else (-1 if v4 < v44 else 0))
                            if v44 <= 0: pc = 970; continue
                            pc = 960; continue
                        elif pc == 960:
                            v0 = arg0
                            v0 = v0.wtIni
                            v44 = v0
                            v0 = v44
                            v4 = v0.n
                            pc = 970; continue
                        elif pc == 970:
                            v44 = 4000.0
                            v46 = 1.0
                            v0 = v46
                            _res = (v4 ** v0)
                            v46 = _res
                            v40 = v44 * v46
                            v44 = 1.0
                            v46 = 0.64
                            v0 = arg0
                            v0 = v0.wtCur
                            v48 = v0
                            v0 = v48
                            v0 = v0.s
                            v48 = v0
                            v50 = 0.6
                            _res = (v48 ** v50)
                            v48 = _res
                            v46 = v46 * v48
                            v28 = v44 - v46
                            v26 = 1.0
                            v44 = v8 + v34
                            v44 = v44 + v24
                            v44 = v44 + v32
                            v44 = v44 + v18
                            v44 = v44 + v20
                            v44 = v44 + v16
                            v44 = v44 + v22
                            v46 = 2.0
                            v0 = v36
                            v2 = v46
                            _res = (v0 ** v2)
                            v46 = _res
                            v48 = 2.0
                            v0 = v42
                            v2 = v48
                            _res = (v0 ** v2)
                            v48 = _res
                            v46 = v46 + v48
                            v48 = 2.0
                            v0 = v38
                            v2 = v48
                            _res = (v0 ** v2)
                            v48 = _res
                            v46 = v46 + v48
                            v48 = 2.0
                            v0 = v40
                            v2 = v48
                            _res = (v0 ** v2)
                            v48 = _res
                            v46 = v46 + v48
                            v48 = 0.5
                            _res = (v46 ** v48)
                            v46 = _res
                            v44 = v44 + v46
                            v44 = v44 + v12
                            v44 = v44 + v14
                            v44 = v44 + v10
                            v44 = v44 + v30
                            v44 = v44 * v26
                            v6 = v44 * v28
                            return v6
                        elif pc == 1100:
                            v32 = 0.0
                            pc = 392; continue
    @staticmethod
    def ys_ts(arg0):
        _res = MechProp.yieldStress(arg0)
        v0 = _res
        _res = MechProp.tensileStress(arg0)
        v2 = _res
        v0 = v0 / v2
        return v0

class Phys:
    def __init__(self):
        return
    @staticmethod
    def diffCFerrite(arg0, arg1):
        v10 = 8.314
        v8 = 100.0
        v2 = 83800.0
        v4 = 3770000.0
        v6 = arg1.mn
        v4 = v4 * v6
        v4 = v4 / v8
        v2 = v2 + v4
        v4 = 312500.0
        v6 = arg1.si
        v4 = v4 * v6
        v4 = v4 / v8
        v2 = v2 + v4
        v4 = 4563200.0
        v6 = arg1.cr
        v4 = v4 * v6
        v4 = v4 / v8
        v2 = v2 + v4
        v4 = 1236800.0
        v6 = arg1.ni
        v4 = v4 * v6
        v4 = v4 / v8
        v2 = v2 + v4
        v4 = 1486700.0
        v6 = arg1.mo
        v4 = v4 * v6
        v4 = v4 / v8
        v0 = v2 + v4
        v2 = 1.3e-07
        v4 = 0.00026000000000000003
        v4 = v4 * v0
        v4 = v4 / v10
        _res = math.exp(v4)
        v4 = _res
        v2 = v2 * v4
        v4 = -v0
        v4 = v4 / v10
        v4 = v4 / arg0
        _res = math.exp(v4)
        v4 = _res
        v2 = v2 * v4
        return v2
    @staticmethod
    def diffCGrow(arg0, arg1, arg2, arg3, arg4):
        pc = 0
        while True:
            if pc < 595:
                if pc < 307:
                    if pc < 111:
                        if pc == 0:
                            v2 = 0.0
                            v64 = arg1 - arg2
                            v66 = 0
                            pc = 6; continue
                        elif pc == 6:
                            v67 = 1
                            v0 = v66
                            v1 = v67
                            if v0 > v1: pc = 1602; continue
                            pc = 14; continue
                        elif pc == 14:
                            v0 = v66
                            v0 = v0
                            v72 = v0
                            v72 = v72 * v64
                            v70 = arg2 + v72
                            v72 = 0.06
                            v67 = (1 if v70 > v72 else (-1 if v70 < v72 else 0))
                            if v67 <= 0: pc = 37; continue
                            pc = 32; continue
                        elif pc == 32:
                            v70 = 0.06
                            pc = 37; continue
                        elif pc == 37:
                            v67 = 2
                            v0 = arg0
                            v1 = v67
                            if v0 != v1: pc = 114; continue
                            pc = 45; continue
                        elif pc == 45:
                            v72 = 4.53e-07
                            v74 = 1.0
                            v76 = 1.0
                            v76 = v76 - v70
                            v76 = v76 * v70
                            v78 = 8339.9
                            v76 = v76 * v78
                            v76 = v76 / arg3
                            v74 = v74 + v76
                            v72 = v72 * v74
                            v74 = 1.0
                            v74 = v74 / arg3
                            v76 = 0.00022210000000000003
                            v74 = v74 - v76
                            v0 = v74
                            v0 = -v0
                            v74 = v0
                            v76 = 17767.0
                            v78 = 26436.0
                            v78 = v78 * v70
                            v76 = v76 - v78
                            v74 = v74 * v76
                            _res = math.exp(v74)
                            v74 = _res
                            v72 = v72 * v74
                            v2 = v2 + v72
                            pc = 111; continue
                    else:
                        if pc < 130:
                            if pc == 111:
                                v66 = v66 + 1
                                pc = 6; continue
                            elif pc == 114:
                                if arg0 != 0: pc = 839; continue
                                pc = 116; continue
                            elif pc == 116:
                                v34 = 21752.4
                                v72 = 1273.0
                                v67 = (1 if arg3 > v72 else (-1 if arg3 < v72 else 0))
                                if v67 >= 0: pc = 1574; continue
                                pc = 130; continue
                        else:
                            if pc == 130:
                                v42 = -777300.0
                                pc = 135; continue
                            elif pc == 135:
                                v28 = 1041870.8
                                v30 = 1357840.0
                                v32 = 65220.0
                                v38 = -13150.0
                                v26 = 146612.0
                                v36 = 763500.0
                                v52 = -506983.4
                                v72 = 1273.0
                                v67 = (1 if arg3 > v72 else (-1 if arg3 < v72 else 0))
                                if v67 >= 0: pc = 1581; continue
                                pc = 179; continue
                            elif pc == 179:
                                v58 = 700200.0
                                pc = 184; continue
                            elif pc == 184:
                                v46 = -2117897.2
                                v48 = -8825400.0
                                v50 = -475622.2
                                v56 = -896000.0
                                v44 = -2920093.2
                                v54 = -15184000.0
                                v72 = 9.554
                                _res = math.exp(v72)
                                v72 = _res
                                v74 = 1e-11
                                v4 = v72 * v74
                                v68 = 0.000258788
                                v62 = 0.0
                                v72 = -231000.0
                                v0 = arg4
                                v0 = v0.si
                                v74 = v0
                                v74 = v74 * v58
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.mn
                                v74 = v0
                                v74 = v74 * v52
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.ni
                                v74 = v0
                                v74 = v74 * v56
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.al
                                v74 = v0
                                v74 = v74 * v44
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.mo
                                v74 = v0
                                v74 = v74 * v54
                                v60 = v72 + v74
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v74 = 0.015
                                v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                                if v67 >= 0: pc = 317; continue
                                pc = 307; continue
                else:
                    if pc < 416:
                        if pc == 307:
                            v0 = arg4
                            v0 = v0.cr
                            v72 = v0
                            v72 = v72 * v46
                            v60 = v60 + v72
                            pc = 317; continue
                        elif pc == 317:
                            v0 = arg4
                            v0 = v0.cr
                            v72 = v0
                            v74 = 0.015
                            v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                            if v67 < 0: pc = 373; continue
                            pc = 332; continue
                        elif pc == 332:
                            v0 = arg4
                            v0 = v0.cr
                            v72 = v0
                            v74 = 0.03
                            v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                            if v67 >= 0: pc = 373; continue
                            pc = 347; continue
                        elif pc == 347:
                            v72 = 0.015
                            v72 = v72 * v46
                            v72 = v72 + v60
                            v0 = arg4
                            v0 = v0.cr
                            v74 = v0
                            v76 = 0.015
                            v74 = v74 - v76
                            v74 = v74 * v48
                            v60 = v72 + v74
                            pc = 373; continue
                        elif pc == 373:
                            v0 = arg4
                            v0 = v0.cr
                            v72 = v0
                            v74 = 0.03
                            v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                            if v67 < 0: pc = 416; continue
                            pc = 388; continue
                        elif pc == 388:
                            v72 = v46 + v48
                            v74 = 0.015
                            v72 = v72 * v74
                            v72 = v72 + v60
                            v0 = arg4
                            v0 = v0.cr
                            v74 = v0
                            v76 = 0.03
                            v74 = v74 - v76
                            v74 = v74 * v50
                            v60 = v72 + v74
                            pc = 416; continue
                    else:
                        if pc < 511:
                            if pc == 416:
                                v72 = 137772.05
                                v0 = arg4
                                v0 = v0.si
                                v74 = v0
                                v74 = v74 * v42
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.mn
                                v74 = v0
                                v74 = v74 * v34
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.ni
                                v74 = v0
                                v74 = v74 * v38
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.al
                                v74 = v0
                                v74 = v74 * v26
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.mo
                                v74 = v0
                                v74 = v74 * v36
                                v24 = v72 + v74
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v74 = 0.015
                                v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                                if v67 >= 0: pc = 496; continue
                                pc = 486; continue
                            elif pc == 486:
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v72 = v72 * v28
                                v24 = v24 + v72
                                pc = 496; continue
                            elif pc == 496:
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v74 = 0.015
                                v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                                if v67 < 0: pc = 552; continue
                                pc = 511; continue
                        else:
                            if pc == 511:
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v74 = 0.03
                                v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                                if v67 >= 0: pc = 552; continue
                                pc = 526; continue
                            elif pc == 526:
                                v72 = 0.015
                                v72 = v72 * v28
                                v72 = v72 + v24
                                v0 = arg4
                                v0 = v0.cr
                                v74 = v0
                                v76 = 0.015
                                v74 = v74 - v76
                                v74 = v74 * v30
                                v24 = v72 + v74
                                pc = 552; continue
                            elif pc == 552:
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v74 = 0.03
                                v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                                if v67 < 0: pc = 595; continue
                                pc = 567; continue
                            elif pc == 567:
                                v72 = v28 + v30
                                v74 = 0.015
                                v72 = v72 * v74
                                v72 = v72 + v24
                                v0 = arg4
                                v0 = v0.cr
                                v74 = v0
                                v76 = 0.03
                                v74 = v74 - v76
                                v74 = v74 * v32
                                v24 = v72 + v74
                                pc = 595; continue
            else:
                if pc < 1147:
                    if pc < 915:
                        if pc == 595:
                            v12 = -34671.0
                            v20 = -34671.0
                            v14 = -43438.0
                            v72 = -11977.0
                            v74 = 6.8194
                            v74 = v74 * arg3
                            v10 = v72 + v74
                            v72 = -14902.0
                            v74 = 7.5
                            v74 = v74 * arg3
                            v18 = v72 + v74
                            v8 = -34671.0
                            v72 = -11977.0
                            v74 = 6.8194
                            v74 = v74 * arg3
                            v16 = v72 + v74
                            v72 = 2.0
                            v74 = 1.0
                            v0 = arg4
                            v0 = v0.si
                            v76 = v0
                            v74 = v74 - v76
                            v0 = arg4
                            v0 = v0.mn
                            v76 = v0
                            v74 = v74 - v76
                            v0 = arg4
                            v0 = v0.cr
                            v76 = v0
                            v74 = v74 - v76
                            v0 = arg4
                            v0 = v0.ni
                            v76 = v0
                            v74 = v74 - v76
                            v0 = arg4
                            v0 = v0.al
                            v76 = v0
                            v74 = v74 - v76
                            v0 = arg4
                            v0 = v0.mo
                            v76 = v0
                            v74 = v74 - v76
                            v74 = v74 * v12
                            v0 = arg4
                            v0 = v0.si
                            v76 = v0
                            v76 = v76 * v20
                            v74 = v74 + v76
                            v0 = arg4
                            v0 = v0.mn
                            v76 = v0
                            v76 = v76 * v14
                            v74 = v74 + v76
                            v0 = arg4
                            v0 = v0.cr
                            v76 = v0
                            v76 = v76 * v10
                            v74 = v74 + v76
                            v0 = arg4
                            v0 = v0.ni
                            v76 = v0
                            v76 = v76 * v18
                            v74 = v74 + v76
                            v0 = arg4
                            v0 = v0.al
                            v76 = v0
                            v76 = v76 * v8
                            v74 = v74 + v76
                            v0 = arg4
                            v0 = v0.mo
                            v76 = v0
                            v76 = v76 * v16
                            v74 = v74 + v76
                            v72 = v72 * v74
                            v74 = 8.314
                            v74 = v74 * arg3
                            v22 = v72 / v74
                            v72 = v62 * v70
                            v72 = v72 * v70
                            v74 = v60 * v70
                            v72 = v72 + v74
                            v40 = v72 + v24
                            v0 = v40
                            v0 = -v0
                            v72 = v0
                            v74 = 8.314
                            v74 = v74 * arg3
                            v72 = v72 / v74
                            _res = math.exp(v72)
                            v72 = _res
                            v72 = v72 * v4
                            v74 = 1.0
                            v76 = 1.0
                            v76 = v76 - v70
                            v76 = v76 * v70
                            v76 = v76 * v22
                            v74 = v74 - v76
                            v72 = v72 * v74
                            v74 = v40 * v68
                            v76 = 8.314
                            v74 = v74 / v76
                            _res = math.exp(v74)
                            v74 = _res
                            v6 = v72 * v74
                            v2 = v2 + v6
                            pc = 839; continue
                        elif pc == 839:
                            v67 = 1
                            v0 = arg0
                            v1 = v67
                            if v0 != v1: pc = 111; continue
                            pc = 847; continue
                        elif pc == 847:
                            v34 = 18733.2
                            v72 = 1273.0
                            v67 = (1 if arg3 > v72 else (-1 if arg3 < v72 else 0))
                            if v67 >= 0: pc = 1588; continue
                            pc = 861; continue
                        elif pc == 861:
                            v42 = -786130.0
                            pc = 866; continue
                        elif pc == 866:
                            v28 = 1078820.8
                            v30 = 1300000.0
                            v32 = 69550.0
                            v38 = -13910.0
                            v26 = 144499.7
                            v36 = 797300.0
                            v52 = -472060.45
                            v72 = 1273.0
                            v67 = (1 if arg3 > v72 else (-1 if arg3 < v72 else 0))
                            if v67 >= 0: pc = 1595; continue
                            pc = 910; continue
                        elif pc == 910:
                            v58 = 1153207.3
                            pc = 915; continue
                    else:
                        if pc < 1063:
                            if pc == 915:
                                v46 = -3467997.2
                                v48 = -6963900.0
                                v50 = -606844.8
                                v56 = -891104.3
                                v44 = -2921744.3
                                v54 = -15550000.0
                                v72 = 1.7002
                                _res = math.exp(v72)
                                v72 = _res
                                v74 = 1e-11
                                v4 = v72 * v74
                                v68 = 0.000258788
                                v62 = 0.0
                                v72 = -232893.275
                                v0 = arg4
                                v0 = v0.si
                                v74 = v0
                                v74 = v74 * v58
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.mn
                                v74 = v0
                                v74 = v74 * v52
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.ni
                                v74 = v0
                                v74 = v74 * v56
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.al
                                v74 = v0
                                v74 = v74 * v44
                                v72 = v72 + v74
                                v0 = arg4
                                v0 = v0.mo
                                v74 = v0
                                v74 = v74 * v54
                                v60 = v72 + v74
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v74 = 0.015
                                v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                                if v67 >= 0: pc = 1048; continue
                                pc = 1038; continue
                            elif pc == 1038:
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v72 = v72 * v46
                                v60 = v60 + v72
                                pc = 1048; continue
                            elif pc == 1048:
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v74 = 0.015
                                v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                                if v67 < 0: pc = 1104; continue
                                pc = 1063; continue
                        else:
                            if pc == 1063:
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v74 = 0.03
                                v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                                if v67 >= 0: pc = 1104; continue
                                pc = 1078; continue
                            elif pc == 1078:
                                v72 = 0.015
                                v72 = v72 * v46
                                v72 = v72 + v60
                                v0 = arg4
                                v0 = v0.cr
                                v74 = v0
                                v76 = 0.015
                                v74 = v74 - v76
                                v74 = v74 * v48
                                v60 = v72 + v74
                                pc = 1104; continue
                            elif pc == 1104:
                                v0 = arg4
                                v0 = v0.cr
                                v72 = v0
                                v74 = 0.03
                                v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                                if v67 < 0: pc = 1147; continue
                                pc = 1119; continue
                            elif pc == 1119:
                                v72 = v46 + v48
                                v74 = 0.015
                                v72 = v72 * v74
                                v72 = v72 + v60
                                v0 = arg4
                                v0 = v0.cr
                                v74 = v0
                                v76 = 0.03
                                v74 = v74 - v76
                                v74 = v74 * v50
                                v60 = v72 + v74
                                pc = 1147; continue
                else:
                    if pc < 1298:
                        if pc == 1147:
                            v72 = 126772.05
                            v0 = arg4
                            v0 = v0.si
                            v74 = v0
                            v74 = v74 * v42
                            v72 = v72 + v74
                            v0 = arg4
                            v0 = v0.mn
                            v74 = v0
                            v74 = v74 * v34
                            v72 = v72 + v74
                            v0 = arg4
                            v0 = v0.ni
                            v74 = v0
                            v74 = v74 * v38
                            v72 = v72 + v74
                            v0 = arg4
                            v0 = v0.al
                            v74 = v0
                            v74 = v74 * v26
                            v72 = v72 + v74
                            v0 = arg4
                            v0 = v0.mo
                            v74 = v0
                            v74 = v74 * v36
                            v24 = v72 + v74
                            v0 = arg4
                            v0 = v0.cr
                            v72 = v0
                            v74 = 0.015
                            v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                            if v67 >= 0: pc = 1227; continue
                            pc = 1217; continue
                        elif pc == 1217:
                            v0 = arg4
                            v0 = v0.cr
                            v72 = v0
                            v72 = v72 * v28
                            v24 = v24 + v72
                            pc = 1227; continue
                        elif pc == 1227:
                            v0 = arg4
                            v0 = v0.cr
                            v72 = v0
                            v74 = 0.015
                            v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                            if v67 < 0: pc = 1283; continue
                            pc = 1242; continue
                        elif pc == 1242:
                            v0 = arg4
                            v0 = v0.cr
                            v72 = v0
                            v74 = 0.03
                            v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                            if v67 >= 0: pc = 1283; continue
                            pc = 1257; continue
                        elif pc == 1257:
                            v72 = 0.015
                            v72 = v72 * v28
                            v72 = v72 + v24
                            v0 = arg4
                            v0 = v0.cr
                            v74 = v0
                            v76 = 0.015
                            v74 = v74 - v76
                            v74 = v74 * v30
                            v24 = v72 + v74
                            pc = 1283; continue
                        elif pc == 1283:
                            v0 = arg4
                            v0 = v0.cr
                            v72 = v0
                            v74 = 0.03
                            v67 = (1 if v72 > v74 else (-1 if v72 < v74 else 0))
                            if v67 < 0: pc = 1326; continue
                            pc = 1298; continue
                    else:
                        if pc < 1581:
                            if pc == 1298:
                                v72 = v28 + v30
                                v74 = 0.015
                                v72 = v72 * v74
                                v72 = v72 + v24
                                v0 = arg4
                                v0 = v0.cr
                                v74 = v0
                                v76 = 0.03
                                v74 = v74 - v76
                                v74 = v74 * v32
                                v24 = v72 + v74
                                pc = 1326; continue
                            elif pc == 1326:
                                v12 = -34671.0
                                v20 = -34671.0
                                v14 = -43438.0
                                v72 = -11977.0
                                v74 = 6.8194
                                v74 = v74 * arg3
                                v10 = v72 + v74
                                v72 = -14902.0
                                v74 = 7.5
                                v74 = v74 * arg3
                                v18 = v72 + v74
                                v8 = -34671.0
                                v72 = -11977.0
                                v74 = 6.8194
                                v74 = v74 * arg3
                                v16 = v72 + v74
                                v72 = 2.0
                                v74 = 1.0
                                v0 = arg4
                                v0 = v0.si
                                v76 = v0
                                v74 = v74 - v76
                                v0 = arg4
                                v0 = v0.mn
                                v76 = v0
                                v74 = v74 - v76
                                v0 = arg4
                                v0 = v0.cr
                                v76 = v0
                                v74 = v74 - v76
                                v0 = arg4
                                v0 = v0.ni
                                v76 = v0
                                v74 = v74 - v76
                                v0 = arg4
                                v0 = v0.al
                                v76 = v0
                                v74 = v74 - v76
                                v0 = arg4
                                v0 = v0.mo
                                v76 = v0
                                v74 = v74 - v76
                                v74 = v74 * v12
                                v0 = arg4
                                v0 = v0.si
                                v76 = v0
                                v76 = v76 * v20
                                v74 = v74 + v76
                                v0 = arg4
                                v0 = v0.mn
                                v76 = v0
                                v76 = v76 * v14
                                v74 = v74 + v76
                                v0 = arg4
                                v0 = v0.cr
                                v76 = v0
                                v76 = v76 * v10
                                v74 = v74 + v76
                                v0 = arg4
                                v0 = v0.ni
                                v76 = v0
                                v76 = v76 * v18
                                v74 = v74 + v76
                                v0 = arg4
                                v0 = v0.al
                                v76 = v0
                                v76 = v76 * v8
                                v74 = v74 + v76
                                v0 = arg4
                                v0 = v0.mo
                                v76 = v0
                                v76 = v76 * v16
                                v74 = v74 + v76
                                v72 = v72 * v74
                                v74 = 8.314
                                v74 = v74 * arg3
                                v22 = v72 / v74
                                v72 = v62 * v70
                                v72 = v72 * v70
                                v74 = v60 * v70
                                v72 = v72 + v74
                                v40 = v72 + v24
                                v0 = v40
                                v0 = -v0
                                v72 = v0
                                v74 = 8.314
                                v74 = v74 * arg3
                                v72 = v72 / v74
                                _res = math.exp(v72)
                                v72 = _res
                                v72 = v72 * v4
                                v74 = 1.0
                                v76 = 1.0
                                v76 = v76 - v70
                                v76 = v76 * v70
                                v76 = v76 * v22
                                v74 = v74 - v76
                                v72 = v72 * v74
                                v74 = v40 * v68
                                v76 = 8.314
                                v74 = v74 / v76
                                _res = math.exp(v74)
                                v74 = _res
                                v72 = v72 * v74
                                v6 = v72 * arg3
                                v2 = v2 + v6
                                pc = 111; continue
                            elif pc == 1574:
                                v42 = 192650.0
                                pc = 135; continue
                        else:
                            if pc == 1581:
                                v58 = -4044000.0
                                pc = 184; continue
                            elif pc == 1588:
                                v42 = 205050.0
                                pc = 866; continue
                            elif pc == 1595:
                                v58 = -4039438.1
                                pc = 915; continue
                            elif pc == 1602:
                                v72 = 2.0
                                v72 = v2 / v72
                                return v72
    @staticmethod
    def diffNucl(arg0, arg1):
        v6 = 0.5
        v8 = 310000.0
        v10 = -270000.0
        v12 = 1.0
        v14 = -0.394
        v0 = arg1
        v0 = v0.c
        v16 = v0
        v14 = v14 * v16
        _res = math.exp(v14)
        v14 = _res
        v12 = v12 - v14
        v10 = v10 * v12
        v8 = v8 + v10
        v10 = 94000.0
        v0 = arg1
        v12 = v0.mn
        v14 = 0.31
        _res = (v12 ** v14)
        v12 = _res
        v10 = v10 * v12
        v8 = v8 + v10
        v10 = 9000.0
        v0 = arg1
        v12 = v0.si
        v14 = 1.0
        _res = (v12 ** v14)
        v12 = _res
        v10 = v10 * v12
        v8 = v8 + v10
        v10 = 62000.0
        v0 = arg1
        v12 = v0.mo
        v14 = 0.5
        _res = (v12 ** v14)
        v12 = _res
        v10 = v10 * v12
        v8 = v8 + v10
        v10 = 9000.0
        v0 = arg1
        v12 = v0.ni
        v14 = 1.0
        _res = (v12 ** v14)
        v12 = _res
        v10 = v10 * v12
        v8 = v8 + v10
        v10 = 9000.0
        v0 = arg1
        v12 = v0.cu
        v14 = 1.0
        _res = (v12 ** v14)
        v12 = _res
        v10 = v10 * v12
        v8 = v8 + v10
        v10 = 8000.0
        v0 = arg1
        v12 = v0.cr
        v14 = 0.9
        _res = (v12 ** v14)
        v12 = _res
        v10 = v10 * v12
        v8 = v8 + v10
        v10 = 158000.0
        v0 = arg1
        v12 = v0.nb
        v14 = 0.3
        _res = (v12 ** v14)
        v12 = _res
        v10 = v10 * v12
        v8 = v8 + v10
        v10 = 0.0
        v0 = arg1
        v12 = v0.v
        v14 = 1.0
        _res = (v12 ** v14)
        v12 = _res
        v10 = v10 * v12
        v8 = v8 + v10
        v10 = 82128.0
        v0 = arg1
        v12 = v0.ti
        v14 = 0.401
        _res = (v12 ** v14)
        v12 = _res
        v10 = v10 * v12
        v8 = v8 + v10
        v4 = v6 * v8
        v6 = 6.31e-11
        v8 = 1.0115000000000002e-05
        v8 = v8 * v4
        v10 = 8.314
        v8 = v8 / v10
        _res = math.exp(v8)
        v8 = _res
        v2 = v6 * v8
        v6 = -v4
        v8 = 8.314
        v6 = v6 / v8
        v6 = v6 / arg0
        _res = math.exp(v6)
        v6 = _res
        v6 = v6 * v2
        return v6
    @staticmethod
    def eDriveEnergy(arg0, arg1, arg2, arg3, arg4):
        pc = 0
        while True:
            if pc == 0:
                v2 = Energy.__new__(Energy)
                v2.__init__()
                _sw = {0: 11, 1: 8, 2: 8, 3: 111, 4: 227}
                if arg0 in _sw: pc = _sw[arg0]; continue
                pc = 8; continue
            elif pc == 8:
                v4 = 0.0
                pc = 10; continue
            elif pc == 10:
                return v4
            elif pc == 11:
                v0 = arg2
                _res = v2.eG_alpha(arg1, v0)
                v4 = _res
                v3 = 0
                v6 = arg2[v3]
                v3 = 0
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v8 = _res
                v6 = v6 * v8
                v3 = 1
                v8 = arg2[v3]
                v3 = 1
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v3 = 2
                v8 = arg2[v3]
                v3 = 2
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v3 = 3
                v8 = arg2[v3]
                v3 = 3
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v3 = 4
                v8 = arg2[v3]
                v3 = 4
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v3 = 5
                v8 = arg2[v3]
                v3 = 5
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v8 = 3.0
                v3 = 6
                v10 = arg2[v3]
                v8 = v8 * v10
                v3 = 6
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v4 = v4 - v6
                v6 = 7.0449995044e-06
                v4 = v4 / v6
                pc = 10; continue
            elif pc == 111:
                v0 = arg4
                _res = v2.eG_Cem(arg1, v0)
                v4 = _res
                v6 = 3.0
                v3 = 0
                v8 = arg4[v3]
                v6 = v6 * v8
                v3 = 0
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v8 = _res
                v6 = v6 * v8
                v8 = 3.0
                v3 = 1
                v10 = arg4[v3]
                v8 = v8 * v10
                v3 = 1
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v8 = 3.0
                v3 = 3
                v10 = arg4[v3]
                v8 = v8 * v10
                v3 = 3
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v8 = 3.0
                v3 = 4
                v10 = arg4[v3]
                v8 = v8 * v10
                v3 = 4
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v8 = 3.0
                v3 = 5
                v10 = arg4[v3]
                v8 = v8 * v10
                v3 = 5
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v8 = 3.0
                v3 = 2
                v10 = arg4[v3]
                v8 = v8 * v10
                v3 = 2
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v3 = 6
                v8 = arg4[v3]
                v3 = 6
                v0 = arg3
                _res = v2.eCP_gamma(arg1, v0, v3)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 + v8
                v4 = v4 - v6
                v6 = 2.3218770430000003e-05
                v4 = v4 / v6
                pc = 10; continue
            elif pc == 227:
                v0 = arg2
                _res = v2.eG_alpha(arg1, v0)
                v4 = _res
                v0 = arg3
                _res = v2.eG_gamma(arg1, v0)
                v6 = _res
                v4 = v4 - v6
                pc = 10; continue
    @staticmethod
    def energeyActivationSD(arg0):
        v0 = 311690.9
        v2 = 278242.29
        v4 = 1.0
        v6 = -0.394
        v8 = arg0.c
        v6 = v6 * v8
        _res = math.exp(v6)
        v6 = _res
        v4 = v4 - v6
        v2 = v2 * v4
        v0 = v0 - v2
        v2 = 88751.54
        v4 = arg0.mn
        v6 = 0.31
        _res = (v4 ** v6)
        v4 = _res
        v2 = v2 * v4
        v0 = v0 + v2
        v2 = 22801.39
        v4 = arg0.si
        v2 = v2 * v4
        v0 = v0 + v2
        v2 = 84863.54
        v4 = arg0.mo
        v6 = 0.65
        _res = (v4 ** v6)
        v4 = _res
        v2 = v2 * v4
        v0 = v0 + v2
        v2 = 38574.5
        v4 = arg0.ni
        v6 = 0.3
        _res = (v4 ** v6)
        v4 = _res
        v2 = v2 * v4
        v0 = v0 - v2
        v2 = 132594.3
        v4 = arg0.nb
        v6 = 0.263
        _res = (v4 ** v6)
        v4 = _res
        v2 = v2 * v4
        v0 = v0 + v2
        v2 = 82128.24
        v4 = arg0.ti
        v6 = 0.401
        _res = (v4 ** v6)
        v4 = _res
        v2 = v2 * v4
        v0 = v0 + v2
        return v0
    @staticmethod
    def nuclFreque(arg0, arg1, arg2, arg3, arg4, arg5, arg6):
        pc = 0
        while True:
            if pc == 0:
                if arg4 != 0: pc = 45; continue
                pc = 2; continue
            elif pc == 2:
                _res = Phys.diffNucl(arg1, arg2)
                v4 = _res
                v6 = arg5[arg0]
                v8 = 3.0
                _res = (v6 ** v8)
                v6 = _res
                v6 = -v6
                v8 = 1.3799999999999998e-23
                v8 = v8 * arg1
                v10 = 2.0
                v0 = arg3
                _res = (v0 ** v10)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 / v8
                _res = math.exp(v6)
                v6 = _res
                v4 = v4 * v6
                v6 = 10000000000000.0
                v2 = v4 * v6
                pc = 44; continue
            elif pc == 44:
                return v2
            elif pc == 45:
                _res = Phys.diffNucl(arg1, arg2)
                v4 = _res
                v6 = arg5[arg0]
                v8 = 3.0
                _res = (v6 ** v8)
                v6 = _res
                v6 = -v6
                v8 = 1.0
                v10 = 3.0
                v12 = arg6[arg0]
                v10 = v10 * v12
                v8 = v8 + v10
                v10 = arg6[arg0]
                v12 = 2.0
                _res = (v10 ** v12)
                v10 = _res
                v8 = v8 + v10
                v10 = 1.0
                v12 = arg6[arg0]
                v10 = v10 + v12
                v12 = 3.0
                _res = (v10 ** v12)
                v10 = _res
                v8 = v8 / v10
                v6 = v6 * v8
                v8 = 1.3799999999999998e-23
                v8 = v8 * arg1
                v10 = 2.0
                v0 = arg3
                _res = (v0 ** v10)
                v10 = _res
                v8 = v8 * v10
                v6 = v6 / v8
                _res = math.exp(v6)
                v6 = _res
                v4 = v4 * v6
                v6 = 10000000000000.0
                v2 = v4 * v6
                pc = 44; continue

class CEquil:
    def __init__(self):
        return
    @staticmethod
    def wcEquilAu_AuCem(arg0, arg1):
        pc = 0
        while True:
            if pc < 50:
                if pc == 0:
                    v0 = arg1
                    v10 = v0.mn
                    v12 = 2.0
                    v10 = (1 if v10 > v12 else (-1 if v10 < v12 else 0))
                    if v10 >= 0: pc = 374; continue
                    pc = 10; continue
                elif pc == 10:
                    v0 = arg1
                    v10 = v0.si
                    v12 = 2.0
                    v10 = (1 if v10 > v12 else (-1 if v10 < v12 else 0))
                    if v10 >= 0: pc = 374; continue
                    pc = 20; continue
                elif pc == 20:
                    v0 = arg1
                    v10 = v0.cr
                    v12 = 2.0
                    v10 = (1 if v10 > v12 else (-1 if v10 < v12 else 0))
                    if v10 >= 0: pc = 374; continue
                    pc = 30; continue
                elif pc == 30:
                    v0 = arg1
                    v10 = v0.ni
                    v12 = 2.0
                    v10 = (1 if v10 > v12 else (-1 if v10 < v12 else 0))
                    if v10 >= 0: pc = 374; continue
                    pc = 40; continue
                elif pc == 40:
                    v0 = arg1
                    v10 = v0.mo
                    v12 = 2.0
                    v10 = (1 if v10 > v12 else (-1 if v10 < v12 else 0))
                    if v10 >= 0: pc = 374; continue
                    pc = 50; continue
            else:
                if pc == 50:
                    v10 = -0.267
                    v12 = 0.168
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v14 = 3.894
                    v0 = arg1
                    v0 = v0.si
                    v16 = v0
                    v14 = v14 * v16
                    v12 = v12 + v14
                    v14 = 1.484
                    v0 = arg1
                    v0 = v0.cr
                    v16 = v0
                    v14 = v14 * v16
                    v12 = v12 + v14
                    v14 = 0.01
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.116
                    v0 = arg1
                    v14 = v0.mn
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v14 = 8.307
                    v0 = arg1
                    v0 = v0.si
                    v16 = v0
                    v18 = 2.0
                    _res = (v16 ** v18)
                    v16 = _res
                    v14 = v14 * v16
                    v12 = v12 - v14
                    v14 = 2.36
                    v0 = arg1
                    v0 = v0.si
                    v16 = v0
                    v18 = 2.0
                    _res = (v16 ** v18)
                    v16 = _res
                    v14 = v14 * v16
                    v0 = arg1
                    v0 = v0.mn
                    v16 = v0
                    v14 = v14 * v16
                    v12 = v12 + v14
                    v14 = 0.001
                    v12 = v12 * v14
                    v2 = v10 + v12
                    v10 = 3.819
                    v12 = 0.0703
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 1.219
                    v0 = arg1
                    v14 = v0.si
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.1378
                    v0 = arg1
                    v14 = v0.si
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.146
                    v0 = arg1
                    v14 = v0.ni
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.004
                    v0 = arg1
                    v14 = v0.ni
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.267
                    v0 = arg1
                    v14 = v0.mo
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.0043
                    v0 = arg1
                    v14 = v0.mo
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.027
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v0 = arg1
                    v14 = v0.si
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.055
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v0 = arg1
                    v14 = v0.si
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.0001
                    v4 = v10 * v12
                    v10 = 1.4206
                    v12 = 0.0272
                    v0 = arg1
                    v14 = v0.cr
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 1e-06
                    v6 = v10 * v12
                    v10 = 273.15
                    v10 = arg0 - v10
                    v10 = v10 * v4
                    v10 = v10 + v2
                    v12 = 273.15
                    v12 = arg0 - v12
                    v14 = 2.0
                    _res = (v12 ** v14)
                    v12 = _res
                    v12 = v12 * v6
                    v8 = v10 + v12
                    pc = 365; continue
                elif pc == 365:
                    v10 = 0.0
                    v10 = (1 if v8 > v10 else (-1 if v8 < v10 else 0))
                    if v10 >= 0: pc = 373; continue
                    pc = 371; continue
                elif pc == 371:
                    v8 = 0.0
                    pc = 373; continue
                elif pc == 373:
                    return v8
                elif pc == 374:
                    v10 = -0.26789
                    v12 = 0.00698
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.07662
                    v0 = arg1
                    v14 = v0.si
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.01653
                    v0 = arg1
                    v14 = v0.cr
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.0006618800000000001
                    v0 = arg1
                    v14 = v0.cr
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.00521
                    v0 = arg1
                    v14 = v0.ni
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.00014352
                    v0 = arg1
                    v14 = v0.ni
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.012
                    v0 = arg1
                    v14 = v0.mo
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.0006946
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v0 = arg1
                    v14 = v0.si
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.00113
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v0 = arg1
                    v14 = v0.si
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v2 = v10 - v12
                    v10 = 3.86799
                    v12 = 0.31352
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 2.19199
                    v0 = arg1
                    v14 = v0.si
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.77618
                    v0 = arg1
                    v14 = v0.cr
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.26819
                    v0 = arg1
                    v14 = v0.ni
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.60506
                    v0 = arg1
                    v14 = v0.mo
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.17151
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v0 = arg1
                    v14 = v0.si
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.0604
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v0 = arg1
                    v14 = v0.si
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.0001
                    v4 = v10 * v12
                    v10 = 1.41606
                    v12 = 0.01635
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.05772
                    v0 = arg1
                    v14 = v0.si
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.00869
                    v0 = arg1
                    v14 = v0.si
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.02572
                    v0 = arg1
                    v14 = v0.cr
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.00855
                    v0 = arg1
                    v14 = v0.ni
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.00035946
                    v0 = arg1
                    v14 = v0.ni
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.02089
                    v0 = arg1
                    v14 = v0.mo
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 0.0079
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v0 = arg1
                    v14 = v0.si
                    v12 = v12 * v14
                    v10 = v10 + v12
                    v12 = 0.00366
                    v0 = arg1
                    v14 = v0.mn
                    v12 = v12 * v14
                    v0 = arg1
                    v14 = v0.si
                    v16 = 2.0
                    _res = (v14 ** v16)
                    v14 = _res
                    v12 = v12 * v14
                    v10 = v10 - v12
                    v12 = 1e-06
                    v6 = v10 * v12
                    v10 = 273.15
                    v10 = arg0 - v10
                    v10 = v10 * v4
                    v10 = v10 + v2
                    v12 = 273.15
                    v12 = arg0 - v12
                    v14 = 2.0
                    _res = (v12 ** v14)
                    v12 = _res
                    v12 = v12 * v6
                    v8 = v10 + v12
                    pc = 365; continue
    @staticmethod
    def wcEquilAu_AuFe(arg0, arg1):
        pc = 0
        while True:
            if pc < 370:
                if pc < 50:
                    if pc == 0:
                        v0 = arg1
                        v8 = v0.mn
                        v10 = 2.0
                        v8 = (1 if v8 > v10 else (-1 if v8 < v10 else 0))
                        if v8 >= 0: pc = 376; continue
                        pc = 10; continue
                    elif pc == 10:
                        v0 = arg1
                        v8 = v0.si
                        v10 = 2.0
                        v8 = (1 if v8 > v10 else (-1 if v8 < v10 else 0))
                        if v8 >= 0: pc = 376; continue
                        pc = 20; continue
                    elif pc == 20:
                        v0 = arg1
                        v8 = v0.cr
                        v10 = 2.0
                        v8 = (1 if v8 > v10 else (-1 if v8 < v10 else 0))
                        if v8 >= 0: pc = 376; continue
                        pc = 30; continue
                    elif pc == 30:
                        v0 = arg1
                        v8 = v0.ni
                        v10 = 2.0
                        v8 = (1 if v8 > v10 else (-1 if v8 < v10 else 0))
                        if v8 >= 0: pc = 376; continue
                        pc = 40; continue
                    elif pc == 40:
                        v0 = arg1
                        v8 = v0.mo
                        v10 = 2.0
                        v8 = (1 if v8 > v10 else (-1 if v8 < v10 else 0))
                        if v8 >= 0: pc = 376; continue
                        pc = 50; continue
                else:
                    if pc == 50:
                        v8 = 946.79
                        v10 = 53.7
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 52.07
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 14.24
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 9.2
                        v0 = arg1
                        v12 = v0.cr
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 49.62
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 27.05
                        v0 = arg1
                        v12 = v0.mo
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 1.72
                        v0 = arg1
                        v12 = v0.mo
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 14.44
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 4.91
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v2 = v8 - v10
                        v8 = 252.39
                        v10 = 28.8
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 36.72
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 18.3
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 28.31
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 19.69
                        v0 = arg1
                        v12 = v0.mo
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 2.21
                        v0 = arg1
                        v12 = v0.mo
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 8.39
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 5.76
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v4 = v8 - v10
                        v8 = v2 * v2
                        v10 = 2.0
                        v10 = v10 * v2
                        v12 = 273.15
                        v12 = arg0 - v12
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 273.15
                        v10 = arg0 - v10
                        v12 = 2.0
                        _res = (v10 ** v12)
                        v10 = _res
                        v8 = v8 + v10
                        v10 = 2.0
                        _res = (v4 ** v10)
                        v10 = _res
                        v6 = v8 / v10
                        v0 = arg1
                        v8 = v0.c
                        v8 = (1 if v6 > v8 else (-1 if v6 < v8 else 0))
                        if v8 >= 0: pc = 353; continue
                        pc = 349; continue
                    elif pc == 349:
                        v0 = arg1
                        v6 = v0.c
                        pc = 353; continue
                    elif pc == 353:
                        v8 = 0.0
                        v8 = (1 if v6 > v8 else (-1 if v6 < v8 else 0))
                        if v8 >= 0: pc = 361; continue
                        pc = 359; continue
                    elif pc == 359:
                        v6 = 0.0
                        pc = 361; continue
                    elif pc == 361:
                        v8 = 6.67
                        v8 = (1 if v6 > v8 else (-1 if v6 < v8 else 0))
                        if v8 <= 0: pc = 375; continue
                        pc = 370; continue
            else:
                if pc < 838:
                    if pc == 370:
                        v6 = 6.67
                        pc = 375; continue
                    elif pc == 375:
                        return v6
                    elif pc == 376:
                        v8 = 928.1
                        v10 = 56.75
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 2.14
                        v0 = arg1
                        v12 = v0.mn
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 55.74
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 15.51
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 14.17
                        v0 = arg1
                        v12 = v0.cr
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 0.68
                        v0 = arg1
                        v12 = v0.cr
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 53.3
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 2.59
                        v0 = arg1
                        v12 = v0.ni
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 32.16
                        v0 = arg1
                        v12 = v0.mo
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 4.25
                        v0 = arg1
                        v12 = v0.mo
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 20.26
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 0.84
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 6.05
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.mo
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 1.26
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.mo
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v2 = v8 - v10
                        v8 = -232.6
                        v10 = 35.98
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 2.14
                        v0 = arg1
                        v12 = v0.mn
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 79.93
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 11.78
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 5.42
                        v0 = arg1
                        v12 = v0.cr
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 41.27
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 2.94
                        v0 = arg1
                        v12 = v0.ni
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 37.77
                        v0 = arg1
                        v12 = v0.mo
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 5.52
                        v0 = arg1
                        v12 = v0.mo
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 27.53
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 1.3
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 7.75
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.mo
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 1.67
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.mo
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v4 = v8 + v10
                        v8 = 273.15
                        v8 = arg0 - v8
                        v8 = (1 if v8 > v2 else (-1 if v8 < v2 else 0))
                        if v8 >= 0: pc = 1283; continue
                        pc = 808; continue
                    elif pc == 808:
                        v8 = 273.15
                        v8 = arg0 - v8
                        v8 = v8 - v2
                        v8 = v8 / v4
                        v10 = 1.7813
                        _res = (v8 ** v10)
                        v6 = _res
                        v0 = arg1
                        v8 = v0.c
                        v8 = (1 if v6 > v8 else (-1 if v6 < v8 else 0))
                        if v8 >= 0: pc = 838; continue
                        pc = 834; continue
                    elif pc == 834:
                        v0 = arg1
                        v6 = v0.c
                        pc = 838; continue
                else:
                    if pc == 838:
                        v8 = 0.6
                        v8 = (1 if v6 > v8 else (-1 if v6 < v8 else 0))
                        if v8 <= 0: pc = 353; continue
                        pc = 847; continue
                    elif pc == 847:
                        v8 = 928.1
                        v10 = 35.99
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 1.45
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 10.26
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 10.79
                        v0 = arg1
                        v12 = v0.cr
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 33.17
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 1.2
                        v0 = arg1
                        v12 = v0.ni
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 7.54
                        v0 = arg1
                        v12 = v0.mo
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 1.08
                        v0 = arg1
                        v12 = v0.mo
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 1.29
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 2.05
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 1.04
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.mo
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 0.2
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.mo
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v2 = v8 - v10
                        v8 = -232.6
                        v10 = 13.8
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 0.74
                        v0 = arg1
                        v12 = v0.mn
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 3.17
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 8.13
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 4.44
                        v0 = arg1
                        v12 = v0.cr
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 15.14
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 1.2
                        v0 = arg1
                        v12 = v0.ni
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 0.93
                        v0 = arg1
                        v12 = v0.mo
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 1.35
                        v0 = arg1
                        v12 = v0.mo
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 2.44
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 1.78
                        v0 = arg1
                        v12 = v0.mn
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.si
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v8 = v8 + v10
                        v10 = 0.015
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.mo
                        v10 = v10 * v12
                        v8 = v8 - v10
                        v10 = 0.26
                        v0 = arg1
                        v12 = v0.ni
                        v10 = v10 * v12
                        v0 = arg1
                        v12 = v0.mo
                        v14 = 2.0
                        _res = (v12 ** v14)
                        v12 = _res
                        v10 = v10 * v12
                        v4 = v8 + v10
                        v8 = 273.15
                        v8 = arg0 - v8
                        v8 = (1 if v8 > v2 else (-1 if v8 < v2 else 0))
                        if v8 >= 0: pc = 1289; continue
                        pc = 1251; continue
                    elif pc == 1251:
                        v8 = 273.15
                        v8 = arg0 - v8
                        v8 = v8 - v2
                        v8 = v8 / v4
                        v10 = 1.7813
                        _res = (v8 ** v10)
                        v6 = _res
                        v0 = arg1
                        v8 = v0.c
                        v8 = (1 if v6 > v8 else (-1 if v6 < v8 else 0))
                        if v8 >= 0: pc = 353; continue
                        pc = 1277; continue
                    elif pc == 1277:
                        v0 = arg1
                        v6 = v0.c
                        pc = 353; continue
                    elif pc == 1283:
                        v0 = arg1
                        v6 = v0.c
                        pc = 838; continue
                    elif pc == 1289:
                        v0 = arg1
                        v6 = v0.c
                        pc = 353; continue
    @staticmethod
    def wcEquilFe_AuFe(arg0, arg1):
        pc = 0
        while True:
            if pc < 60:
                if pc == 0:
                    v0 = arg1
                    v0 = v0.mn
                    v16 = v0
                    v18 = 2.0
                    v16 = (1 if v16 > v18 else (-1 if v16 < v18 else 0))
                    if v16 >= 0: pc = 413; continue
                    pc = 12; continue
                elif pc == 12:
                    v0 = arg1
                    v0 = v0.si
                    v16 = v0
                    v18 = 2.0
                    v16 = (1 if v16 > v18 else (-1 if v16 < v18 else 0))
                    if v16 >= 0: pc = 413; continue
                    pc = 24; continue
                elif pc == 24:
                    v0 = arg1
                    v0 = v0.cr
                    v16 = v0
                    v18 = 2.0
                    v16 = (1 if v16 > v18 else (-1 if v16 < v18 else 0))
                    if v16 >= 0: pc = 413; continue
                    pc = 36; continue
                elif pc == 36:
                    v0 = arg1
                    v0 = v0.ni
                    v16 = v0
                    v18 = 2.0
                    v16 = (1 if v16 > v18 else (-1 if v16 < v18 else 0))
                    if v16 >= 0: pc = 413; continue
                    pc = 48; continue
                elif pc == 48:
                    v0 = arg1
                    v0 = v0.mo
                    v16 = v0
                    v18 = 2.0
                    v16 = (1 if v16 > v18 else (-1 if v16 < v18 else 0))
                    if v16 >= 0: pc = 413; continue
                    pc = 60; continue
            else:
                if pc == 60:
                    v16 = 0.02395
                    v18 = -1.9
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v20 = 8.29
                    v0 = arg1
                    v0 = v0.si
                    v22 = v0
                    v20 = v20 * v22
                    v18 = v18 - v20
                    v20 = 10.05
                    v0 = arg1
                    v0 = v0.cr
                    v22 = v0
                    v20 = v20 * v22
                    v18 = v18 + v20
                    v20 = 0.87
                    v0 = arg1
                    v0 = v0.ni
                    v22 = v0
                    v20 = v20 * v22
                    v18 = v18 - v20
                    v20 = 8.21
                    v0 = arg1
                    v0 = v0.mo
                    v22 = v0
                    v20 = v20 * v22
                    v18 = v18 + v20
                    v20 = 0.001
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 1.43
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v20 = 3.26
                    v0 = arg1
                    v0 = v0.si
                    v22 = v0
                    v24 = 2.0
                    _res = (v22 ** v24)
                    v22 = _res
                    v20 = v20 * v22
                    v18 = v18 + v20
                    v20 = 1.29
                    v0 = arg1
                    v0 = v0.ni
                    v22 = v0
                    v24 = 2.0
                    _res = (v22 ** v24)
                    v22 = _res
                    v20 = v20 * v22
                    v18 = v18 - v20
                    v20 = 0.0001
                    v18 = v18 * v20
                    v2 = v16 + v18
                    v16 = 7.12
                    v18 = 0.5835
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.0683
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 1.4545
                    v0 = arg1
                    v0 = v0.cr
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.018
                    v0 = arg1
                    v0 = v0.cr
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.5186
                    v0 = arg1
                    v0 = v0.mo
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 1e-05
                    v4 = v16 * v18
                    v16 = -1.0723
                    v18 = 0.1875
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.073
                    v0 = arg1
                    v0 = v0.ni
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.0047
                    v0 = arg1
                    v0 = v0.ni
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 1e-07
                    v6 = v16 * v18
                    v16 = 273.15
                    v16 = arg0 - v16
                    v16 = v16 * v4
                    v16 = v16 + v2
                    v18 = 273.15
                    v18 = arg0 - v18
                    v20 = 2.0
                    _res = (v18 ** v20)
                    v18 = _res
                    v18 = v18 * v6
                    v14 = v16 + v18
                    pc = 404; continue
                elif pc == 404:
                    v16 = 0.0
                    v16 = (1 if v14 > v16 else (-1 if v14 < v16 else 0))
                    if v16 >= 0: pc = 412; continue
                    pc = 410; continue
                elif pc == 410:
                    v14 = 0.0
                    pc = 412; continue
                elif pc == 412:
                    return v14
                elif pc == 413:
                    v16 = 0.02626
                    v18 = 0.02432
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.00201
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.01504
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.00739
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.0006347950000000001
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v22 = 3.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.01632
                    v0 = arg1
                    v0 = v0.cr
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.000997387
                    v0 = arg1
                    v0 = v0.cr
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.0337
                    v0 = arg1
                    v0 = v0.ni
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.00206
                    v0 = arg1
                    v0 = v0.ni
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.02631
                    v0 = arg1
                    v0 = v0.mo
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.00542
                    v0 = arg1
                    v0 = v0.mo
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.00205
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.0002887
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v8 = v16 - v18
                    v16 = 6.51975
                    v18 = 5.5403
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.4333
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.55011
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.88391
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 3.03926
                    v0 = arg1
                    v0 = v0.cr
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.27961
                    v0 = arg1
                    v0 = v0.cr
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 9.05525
                    v0 = arg1
                    v0 = v0.ni
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.47478
                    v0 = arg1
                    v0 = v0.ni
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 5.59243
                    v0 = arg1
                    v0 = v0.mo
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 1.21285
                    v0 = arg1
                    v0 = v0.mo
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.0034
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.0058
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 1e-05
                    v10 = v16 * v18
                    v16 = -1.03487
                    v18 = 0.41069
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.02521
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.09532
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.07731
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.11226
                    v0 = arg1
                    v0 = v0.cr
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.01902
                    v0 = arg1
                    v0 = v0.cr
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.70191
                    v0 = arg1
                    v0 = v0.ni
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.0294
                    v0 = arg1
                    v0 = v0.ni
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.3371
                    v0 = arg1
                    v0 = v0.mo
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.07177
                    v0 = arg1
                    v0 = v0.mo
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 0.05312
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v18 = v18 * v20
                    v16 = v16 - v18
                    v18 = 0.00694
                    v0 = arg1
                    v0 = v0.mn
                    v20 = v0
                    v18 = v18 * v20
                    v0 = arg1
                    v0 = v0.si
                    v20 = v0
                    v22 = 2.0
                    _res = (v20 ** v22)
                    v20 = _res
                    v18 = v18 * v20
                    v16 = v16 + v18
                    v18 = 1e-07
                    v12 = v16 * v18
                    v16 = 273.15
                    v16 = arg0 - v16
                    v16 = v16 * v10
                    v16 = v16 + v8
                    v18 = 273.15
                    v18 = arg0 - v18
                    v20 = 2.0
                    _res = (v18 ** v20)
                    v18 = _res
                    v18 = v18 * v12
                    v14 = v16 + v18
                    pc = 404; continue
    @staticmethod
    def wcEquilFe_FeCem(arg0, arg1):
        pc = 0
        while True:
            if pc == 0:
                v8 = 5.8765
                v10 = 0.30258
                v0 = arg1
                v12 = v0.mn
                v10 = v10 * v12
                v8 = v8 - v10
                v10 = 1.48717
                v0 = arg1
                v12 = v0.si
                v10 = v10 * v12
                v8 = v8 - v10
                v10 = 0.2168
                v0 = arg1
                v12 = v0.si
                v14 = 2.0
                _res = (v12 ** v14)
                v12 = _res
                v10 = v10 * v12
                v8 = v8 + v10
                v10 = 1.49498
                v0 = arg1
                v12 = v0.cr
                v10 = v10 * v12
                v8 = v8 + v10
                v10 = 0.84835
                v0 = arg1
                v12 = v0.cr
                v14 = 2.0
                _res = (v12 ** v14)
                v12 = _res
                v10 = v10 * v12
                v8 = v8 + v10
                v10 = 0.16
                v0 = arg1
                v12 = v0.ni
                v10 = v10 * v12
                v8 = v8 - v10
                v10 = 0.69837
                v0 = arg1
                v12 = v0.mo
                v10 = v10 * v12
                v8 = v8 + v10
                v10 = 1.4482
                v0 = arg1
                v12 = v0.mo
                v14 = 2.0
                _res = (v12 ** v14)
                v12 = _res
                v10 = v10 * v12
                v8 = v8 + v10
                v10 = 1e-06
                v2 = v8 * v10
                v8 = 0.01113
                v10 = 7.30294
                v0 = arg1
                v12 = v0.mn
                v10 = v10 * v12
                v12 = 22.4668
                v0 = arg1
                v14 = v0.si
                v12 = v12 * v14
                v10 = v10 + v12
                v12 = 3.21355
                v0 = arg1
                v14 = v0.si
                v16 = 2.0
                _res = (v14 ** v16)
                v14 = _res
                v12 = v12 * v14
                v10 = v10 - v12
                v12 = 32.5288
                v0 = arg1
                v14 = v0.cr
                v12 = v12 * v14
                v10 = v10 - v12
                v12 = 3.98697
                v0 = arg1
                v14 = v0.ni
                v12 = v12 * v14
                v10 = v10 + v12
                v12 = 36.73
                v0 = arg1
                v14 = v0.mo
                v12 = v12 * v14
                v10 = v10 - v12
                v12 = 1e-05
                v10 = v10 * v12
                v4 = v8 + v10
                v8 = 273.15
                v8 = arg0 - v8
                v8 = v8 * v4
                _res = math.exp(v8)
                v8 = _res
                v6 = v2 * v8
                v8 = 0.0
                v8 = (1 if v6 > v8 else (-1 if v6 < v8 else 0))
                if v8 >= 0: pc = 224; continue
                pc = 222; continue
            elif pc == 222:
                v6 = 0.0
                pc = 224; continue
            elif pc == 224:
                return v6