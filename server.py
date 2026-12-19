"""AusEvol Pro Web — Local FastAPI server for steel microstructure & mechanical properties modeling."""
import base64
import csv
import io
import math
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from engine import AusEvol, Chem, TempCrit

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="AusEvol Pro Web", version="2.5-web")
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class ChemInput(BaseModel):
    c: float = Field(0.06, ge=0.001, le=0.7)
    mn: float = Field(1.60, ge=0.0, le=5.0)
    si: float = Field(0.20, ge=0.0, le=2.0)
    cu: float = Field(0.00, ge=0.0, le=2.0)
    ni: float = Field(0.00, ge=0.0, le=5.0)
    mo: float = Field(0.20, ge=0.0, le=2.0)
    cr: float = Field(0.00, ge=0.0, le=5.0)
    al: float = Field(0.00, ge=0.0, le=0.1)
    nb: float = Field(0.05, ge=0.0, le=0.2)
    v: float = Field(0.05, ge=0.0, le=0.2)
    ti: float = Field(0.01, ge=0.0, le=0.2)
    n: float = Field(0.005, ge=0.0, le=0.1)
    b: float = Field(0.000, ge=0.0, le=0.01)
    s: float = Field(0.000, ge=0.0, le=0.1)
    p: float = Field(0.000, ge=0.0, le=0.1)


class SchedulePoint(BaseModel):
    time: float = Field(..., ge=0.0)
    temp: float = Field(..., ge=-50.0, le=1500.0)


class SimRequest(BaseModel):
    chem: ChemInput
    d_au: float = Field(300.0, ge=5.0, le=1000.0)
    mode: str = Field("cooling_rate", pattern="^(cooling_rate|schedule)$")
    cooling_rate: float = Field(5.0, gt=0.01, le=500.0)
    start_temp: float = Field(950.0, ge=300.0, le=1450.0)
    end_temp: float = Field(20.0, ge=-50.0, le=1000.0)
    schedule: Optional[list[SchedulePoint]] = None


class CCTRequest(BaseModel):
    chem: ChemInput
    d_au: float = Field(50.0, ge=5.0, le=1000.0)
    start_temp: float = Field(950.0, ge=300.0, le=1450.0)
    end_temp: float = Field(20.0, ge=-50.0, le=1000.0)
    rates: list[float] = Field(default_factory=lambda: [0.3, 1.0, 3.0, 5.0, 10.0, 20.0, 40.0, 80.0])


PRESETS = [
    {
        "id": "demo",
        "name": "Demo HSLA (0.06C-1.6Mn-0.2Mo-Nb-V)",
        "description": "Эталонная микролегированная сталь из руководства AusEvol Pro",
        "d_au": 300.0,
        "cooling_rate": 5.0,
        "start_temp": 950.0,
        "end_temp": 20.0,
        "chem": {"c": 0.06, "mn": 1.6, "si": 0.2, "cu": 0.0, "ni": 0.0, "mo": 0.2, "cr": 0.0, "al": 0.0, "nb": 0.05, "v": 0.05, "ti": 0.01, "n": 0.005, "b": 0.0, "s": 0.0, "p": 0.0},
    },
    {
        "id": "x70",
        "name": "API 5L X70 (Трубная сталь)",
        "description": "Низкоуглеродистая трубная сталь класса прочности К60/X70",
        "d_au": 35.0,
        "cooling_rate": 15.0,
        "start_temp": 850.0,
        "end_temp": 20.0,
        "chem": {"c": 0.07, "mn": 1.55, "si": 0.25, "cu": 0.15, "ni": 0.15, "mo": 0.10, "cr": 0.05, "al": 0.03, "nb": 0.05, "v": 0.03, "ti": 0.015, "n": 0.005, "b": 0.0, "s": 0.003, "p": 0.01},
    },
    {
        "id": "x80",
        "name": "API 5L X80 (Высокопрочная трубная)",
        "description": "Бейнитная трубная сталь высокой прочности",
        "d_au": 25.0,
        "cooling_rate": 20.0,
        "start_temp": 830.0,
        "end_temp": 20.0,
        "chem": {"c": 0.06, "mn": 1.75, "si": 0.22, "cu": 0.20, "ni": 0.25, "mo": 0.25, "cr": 0.15, "al": 0.03, "nb": 0.06, "v": 0.02, "ti": 0.015, "n": 0.005, "b": 0.0005, "s": 0.002, "p": 0.008},
    },
    {
        "id": "s355",
        "name": "S355J2 (Конструкционная EN 10025)",
        "description": "Низколегированная строительная сталь феррито-перлитного класса",
        "d_au": 40.0,
        "cooling_rate": 1.5,
        "start_temp": 900.0,
        "end_temp": 20.0,
        "chem": {"c": 0.16, "mn": 1.40, "si": 0.35, "cu": 0.10, "ni": 0.05, "mo": 0.0, "cr": 0.05, "al": 0.03, "nb": 0.02, "v": 0.0, "ti": 0.0, "n": 0.006, "b": 0.0, "s": 0.01, "p": 0.015},
    },
    {
        "id": "09g2s",
        "name": "09Г2С (ГОСТ 19281)",
        "description": "Широко применяемая низколегированная конструкционная сталь",
        "d_au": 50.0,
        "cooling_rate": 2.0,
        "start_temp": 920.0,
        "end_temp": 20.0,
        "chem": {"c": 0.09, "mn": 1.50, "si": 0.65, "cu": 0.10, "ni": 0.10, "mo": 0.0, "cr": 0.10, "al": 0.02, "nb": 0.0, "v": 0.0, "ti": 0.0, "n": 0.006, "b": 0.0, "s": 0.01, "p": 0.015},
    },
    {
        "id": "40cr",
        "name": "40Х / AISI 5140 (Легированная)",
        "description": "Среднеуглеродистая хромистая конструкционная сталь",
        "d_au": 40.0,
        "cooling_rate": 10.0,
        "start_temp": 880.0,
        "end_temp": 20.0,
        "chem": {"c": 0.40, "mn": 0.65, "si": 0.25, "cu": 0.10, "ni": 0.15, "mo": 0.0, "cr": 0.95, "al": 0.02, "nb": 0.0, "v": 0.0, "ti": 0.0, "n": 0.006, "b": 0.0, "s": 0.015, "p": 0.015},
    },
]


def _to_chem(ci: ChemInput) -> Chem:
    c = Chem(**ci.model_dump())
    c.correctChem()
    return c


def _run_simulation(req: SimRequest) -> dict:
    chem = _to_chem(req.chem)
    ae1 = TempCrit.temp_ap1(chem) - 273.15
    ae3 = TempCrit.temp_ap3(chem) - 273.15
    ms = TempCrit.temp_ms(chem) - 273.15

    if req.mode == "schedule":
        if not req.schedule or len(req.schedule) < 2:
            raise HTTPException(400, "График охлаждения должен содержать минимум 2 точки.")
        pts = sorted(req.schedule, key=lambda p: p.time)
        time_temp = [[p.time, p.temp] for p in pts]
        # Estimate effective cooling rate for timeStep()
        dt_tot = max(pts[-1].time - pts[0].time, 1e-3)
        dT_tot = abs(pts[0].temp - pts[-1].temp)
        cR = max(dT_tot / dt_tot, 0.2)
    else:
        if req.start_temp <= req.end_temp:
            raise HTTPException(400, "Начальная температура должна быть выше конечной.")
        dur = (req.start_temp - req.end_temp) / req.cooling_rate
        time_temp = [[0.0, req.start_temp], [dur, req.end_temp]]
        cR = req.cooling_rate

    ae = AusEvol()
    ae.set_wtIni(chem)
    ae.set_dAu(req.d_au)
    ae.set_cR(cR)
    ae.set_timeTemp(time_temp)
    ae.calcMicr()

    history = getattr(ae, "history", [])
    if len(history) > 450:
        step = max(1, len(history) // 450)
        history = history[::step] + ([history[-1]] if history[-1] != history[::step][-1] else [])

    def clean_temp(v: float) -> Optional[float]:
        return None if v is None or v < 0.0 else round(v, 1)

    return {
        "critical_temps": {
            "ae1": round(ae1, 1),
            "ae3": round(ae3, 1),
            "ms": round(ms, 1),
            "temp_pf": clean_temp(ae.get_tempPF()),
            "temp_pe": clean_temp(ae.get_tempPe()),
            "temp_b": clean_temp(ae.get_tempB()),
            "temp_m": clean_temp(ae.get_tempM()),
            "temp_f": clean_temp(ae.get_tempF()),
        },
        "microstructure": {
            "pf": round(max(0.0, ae.get_vFR_PF()), 2),
            "pe": round(max(0.0, ae.get_vFR_PE()), 2),
            "gb": round(max(0.0, ae.get_vFR_GB()), 2),
            "ub": round(max(0.0, ae.get_vFR_UB()), 2),
            "af": round(max(0.0, ae.get_vFR_AF()), 2),
            "m": round(max(0.0, ae.get_vFR_M()), 2),
            "au": round(max(0.0, ae.get_vFR_AU()), 2),
            "d_alpha": round(ae.get_d_alpha(), 2) if ae.get_d_alpha() > 0 else None,
            "d_bainite": round(ae.get_d_bainite(), 2) if ae.get_d_bainite() > 0 else None,
        },
        "mechanical": {
            "yield_stress": round(ae.get_yieldStress(), 1),
            "tensile_stress": round(ae.get_tensileStress(), 1),
            "ys_ts": round(ae.get_ys_ts(), 3),
            "a4": round(ae.get_elongationA4(), 1),
            "a5": round(ae.get_elongationA5(), 1),
            "a10": round(ae.get_elongationA10(), 1),
            "hb": round(ae.get_hardnessHB(), 1),
            "hv": round(ae.get_hardnessHV(), 1),
            "hr": round(ae.get_hardnessHR(), 1),
            "fatt": round(ae.get_tempFATT(), 1),
            "kcv": [
                {"temp": -70, "val": round(ae.get_kcv_70(), 1)},
                {"temp": -60, "val": round(ae.get_kcv_60(), 1)},
                {"temp": -50, "val": round(ae.get_kcv_50(), 1)},
                {"temp": -40, "val": round(ae.get_kcv_40(), 1)},
                {"temp": -30, "val": round(ae.get_kcv_30(), 1)},
                {"temp": -20, "val": round(ae.get_kcv_20(), 1)},
                {"temp": -10, "val": round(ae.get_kcv_10(), 1)},
                {"temp": 0, "val": round(ae.get_kcv0(), 1)},
                {"temp": 10, "val": round(ae.get_kcv10(), 1)},
                {"temp": 20, "val": round(ae.get_kcv20(), 1)},
            ],
        },
        "history": history,
    }


@app.get("/")
def index():
    return FileResponse(str(STATIC_DIR / "index.html"))


@app.get("/api/presets")
def get_presets():
    return PRESETS


@app.post("/api/critical-temps")
def get_critical_temps(chem_in: ChemInput):
    chem = _to_chem(chem_in)
    return {
        "ae1": round(TempCrit.temp_ap1(chem) - 273.15, 1),
        "ae3": round(TempCrit.temp_ap3(chem) - 273.15, 1),
        "ms": round(TempCrit.temp_ms(chem) - 273.15, 1),
    }


@app.post("/api/simulate")
def simulate(req: SimRequest):
    return _run_simulation(req)


def _cct_worker(params: tuple) -> dict:
    chem_dict, d_au, start_temp, end_temp, rate = params
    chem = Chem(**chem_dict)
    chem.correctChem()
    dur = (start_temp - end_temp) / rate
    ae = AusEvol()
    ae.set_wtIni(chem)
    ae.set_dAu(d_au)
    ae.set_cR(rate)
    ae.set_timeTemp([[0.0, start_temp], [dur, end_temp]])
    ae.calcMicr()

    def ct(v: float) -> Optional[float]:
        return None if v is None or v < 0.0 else round(v, 1)

    def tm(t_val: Optional[float]) -> Optional[float]:
        if t_val is None or t_val > start_temp:
            return None
        return round(max(0.05, (start_temp - t_val) / rate), 3)

    t_pf = ct(ae.get_tempPF())
    t_pe = ct(ae.get_tempPe())
    t_b = ct(ae.get_tempB())
    t_m = ct(ae.get_tempM())
    t_f = ct(ae.get_tempF())

    return {
        "rate": rate,
        "dur": round(dur, 2),
        "temp_pf": t_pf, "time_pf": tm(t_pf),
        "temp_pe": t_pe, "time_pe": tm(t_pe),
        "temp_b": t_b, "time_b": tm(t_b),
        "temp_m": t_m, "time_m": tm(t_m),
        "temp_f": t_f, "time_f": tm(t_f),
        "pf": round(max(0.0, ae.get_vFR_PF()), 1),
        "pe": round(max(0.0, ae.get_vFR_PE()), 1),
        "gb": round(max(0.0, ae.get_vFR_GB()), 1),
        "ub": round(max(0.0, ae.get_vFR_UB()), 1),
        "af": round(max(0.0, ae.get_vFR_AF()), 1),
        "m": round(max(0.0, ae.get_vFR_M()), 1),
        "au": round(max(0.0, ae.get_vFR_AU()), 1),
        "hv": round(ae.get_hardnessHV(), 1),
        "yield_stress": round(ae.get_yieldStress(), 1),
        "tensile_stress": round(ae.get_tensileStress(), 1),
        "fatt": round(ae.get_tempFATT(), 1),
        "kcv20": round(ae.get_kcv20(), 1),
        "kcv0": round(ae.get_kcv0(), 1),
        "kcv_20": round(ae.get_kcv_20(), 1),
        "kcv_40": round(ae.get_kcv_40(), 1),
    }


@app.post("/api/cct")
def calc_cct(req: CCTRequest):
    if req.start_temp <= req.end_temp:
        raise HTTPException(400, "Начальная температура должна быть выше конечной.")
    rates = sorted({r for r in req.rates if 0.05 <= r <= 500.0})
    if not rates:
        raise HTTPException(400, "Укажите хотя бы одну корректную скорость охлаждения (0.05–500 °C/с).")
    chem = _to_chem(req.chem)
    ae1 = round(TempCrit.temp_ap1(chem) - 273.15, 1)
    ae3 = round(TempCrit.temp_ap3(chem) - 273.15, 1)
    ms = round(TempCrit.temp_ms(chem) - 273.15, 1)

    chem_dict = req.chem.model_dump()
    tasks = [(chem_dict, req.d_au, req.start_temp, req.end_temp, r) for r in rates]
    workers = min(len(tasks), max(1, (os.cpu_count() or 2)))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(_cct_worker, tasks))

    # Koistinen-Marburger parameters from AusEvol
    import math
    k_km = max(0.005, 0.0224 - 0.0107 * chem.c - 0.0007 * chem.mn - 0.00012 * chem.cr - 0.00005 * chem.ni - 0.0001 * chem.mo)
    ms_50 = round(ms + math.log(0.50) / k_km, 1)
    ms_90 = round(ms + math.log(0.10) / k_km, 1)

    return {
        "start_temp": req.start_temp,
        "end_temp": req.end_temp,
        "ae1": ae1,
        "ae3": ae3,
        "ms": ms,
        "ms_50": ms_50,
        "ms_90": ms_90,
        "rows": rows,
    }


class JMatProDigitizeRequest(BaseModel):
    image_b64: str
    t_min: float = 0.0
    t_max: float = 900.0
    r_min: float = 0.001
    r_max: float = 1000.0
    rates: list[float] = [0.01, 0.03, 0.1, 0.2, 0.3, 0.5, 1, 2, 3, 5, 10, 20, 30, 50, 100]


@app.post("/api/jmatpro/digitize")
def digitize_jmatpro(req: JMatProDigitizeRequest):
    import numpy as np
    from PIL import Image

    b64 = req.image_b64.split(",", 1)[-1]
    try:
        img_bytes = base64.b64decode(b64)
        im = np.array(Image.open(io.BytesIO(img_bytes)).convert("RGB"))
    except Exception as exc:
        raise HTTPException(400, f"Не удалось прочитать изображение: {exc}")

    R = im[:, :, 0].astype(int)
    G = im[:, :, 1].astype(int)
    B = im[:, :, 2].astype(int)

    cyan = (R < 55) & (G > 195) & (B > 195)
    ys, xs = np.where(cyan)
    if len(xs) < 100:
        raise HTTPException(400, "Не найдена голубая логарифмическая сетка JMatPro. Загрузите скриншот диаграммы CCT (Temperature — Cooling rate) из JMatPro.")

    x0, x1, y0, y1 = int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())
    if x1 - x0 < 100 or y1 - y0 < 100:
        raise HTTPException(400, "Слишком маленькая область графика на изображении.")

    t_min, t_max = req.t_min, req.t_max
    r_min, r_max = max(1e-6, req.r_min), max(req.r_min * 10, req.r_max)

    def px_to_t(y_val: float) -> float:
        return round(t_max - (y_val - y0) / (y1 - y0) * (t_max - t_min), 1)

    def r_to_px(rate: float) -> int:
        frac = (math.log10(rate) - math.log10(r_min)) / (math.log10(r_max) - math.log10(r_min))
        return int(round(x0 + frac * (x1 - x0)))

    m_pearlite = (G > 200) & (R < 85) & (B < 85)
    m_bainite = (B > 200) & (R < 85) & (G < 85)
    m_ms = (R > 120) & (R < 220) & (G < 90) & (B > 160)
    m_m50 = (R > 210) & (G < 95) & (B > 110)
    m_m90 = (R > 145) & (G > 45) & (G < 120) & (B < 100)
    m_black = (R < 45) & (G < 45) & (B < 45)

    # Detect horizontal black lines (Ae3, Ae1)
    row_black = m_black[y0 : y1 + 1, x0 : x1 + 1].sum(axis=1)
    horiz_ys = [y0 + i for i, cnt in enumerate(row_black) if cnt > (x1 - x0) * 0.65]
    crit_ys = [hy for hy in horiz_ys if y0 + 4 < hy < y0 + int((y1 - y0) * 0.55)]
    ae3 = px_to_t(min(crit_ys)) if crit_ys else None
    ae1 = px_to_t(max(crit_ys)) if len(crit_ys) >= 2 else None

    m_ferrite = m_black.copy()
    for hy in horiz_ys:
        m_ferrite[max(0, hy - 3) : hy + 4, :] = False
    y_bot_ferrite = y1 - int((y1 - y0) * 0.18)

    def sample_col(mask, xc: int, y_lo: int, y_hi: int, min_px: int = 1):
        if xc < x0 or xc > x1:
            return None
        sub = mask[y_lo:y_hi, max(x0, xc - 2) : min(x1 + 1, xc + 3)]
        yy, _ = np.where(sub)
        if len(yy) < min_px:
            return None
        return px_to_t(y_lo + float(np.median(yy)))

    rows = []
    for rate in sorted({r for r in req.rates if r_min <= r <= r_max}):
        xc = r_to_px(rate)
        t_pf = sample_col(m_ferrite, xc, y0 + 3, y_bot_ferrite, min_px=4)
        t_pe = sample_col(m_pearlite, xc, y0 + 3, y1 - 3)
        t_b = sample_col(m_bainite, xc, y0 + 3, y1 - 3)
        t_ms = sample_col(m_ms, xc, y0 + 3, y1 - 3)
        t_m50 = sample_col(m_m50, xc, y0 + 3, y1 - 3)
        t_m90 = sample_col(m_m90, xc, y0 + 3, y1 - 3)
        if any(v is not None for v in (t_pf, t_pe, t_b, t_ms, t_m50, t_m90)):
            rows.append({
                "rate": rate,
                "temp_pf": t_pf,
                "temp_pe": t_pe,
                "temp_b": t_b,
                "ms": t_ms,
                "ms50": t_m50,
                "ms90": t_m90,
                "hv": None,
            })

    return {
        "ae3": ae3,
        "ae1": ae1,
        "plot_box": {"x0": x0, "x1": x1, "y0": y0, "y1": y1},
        "rows": rows,
    }


@app.post("/api/export/csv")
def export_csv(req: SimRequest):
    res = _run_simulation(req)
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter=";")
    writer.writerow(["t (s)", "Temp (C)", "Austenite (%)", "Polygonal Ferrite (%)", "Pearlite (%)", "Granular Bainite (%)", "Upper/Conv Bainite (%)", "Acicular Ferrite (%)", "Martensite (%)", "C in Austenite (wt.%)"])
    for row in res["history"]:
        writer.writerow([row["t"], row["temp_c"], row["au"], row["pf"], row["pe"], row["gb"], row["ub"], row["ba"], row["m"], row["c_au"]])
    buf.seek(0)
    return StreamingResponse(
        iter([buf.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=ausevol_kinetics.csv"},
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8050)
