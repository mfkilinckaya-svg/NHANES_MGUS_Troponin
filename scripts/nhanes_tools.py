"""
nhanes_tools.py — Projedeki tüm scriptlerin ortak kullandığı yapı taşları (tek kaynak).

Bir hesaplama yöntemi burada değişirse, onu kullanan her script otomatik olarak güncellenir.
Scriptler bu dosyayı şöyle çağırır:   from nhanes_tools import svy_ols, design_cox, read_mortality

İçerik
  read_mortality(raw)             NCHS Linked Mortality 2019 dosyalarını okur (3 döngü)
  svy_ols(formula, data, w)       survey ağırlıklı doğrusal model, tasarıma dayalı varyans
  design_vcov(fitter, X, design)  ağırlıklı Cox modeli için tasarıma dayalı varyans matrisi
  design_cox(x, cov, terms, ...)  survey ağırlıklı Cox modeli + tasarıma dayalı güven aralığı
  set_border(cell, side)          Word tablosunda hücre kenarlığı (python-docx)

Tasarıma dayalı varyans (Taylor doğrusallaştırma): her gözlemin tahmine katkısı (skor) birincil
örnekleme birimlerinde (PSU) toplanır; aynı strata içindeki PSU toplamlarının farklılığından varyans
hesaplanır. Güven aralıkları t dağılımıyla, serbestlik derecesi = PSU sayısı − strata sayısı.
"""
import numpy as np
import pandas as pd
from patsy import dmatrices
from scipy import stats

MORT_FILES = ["1999_2000", "2001_2002", "2003_2004"]


def read_mortality(raw, extra=False):
    """NHANES Public-Use Linked Mortality Files (2019). Sütunlar: SEQN, elig, mortstat, ucod, permth_exm
    (extra=True ise permth_int de). Sabit genişlikli dosya; '.' eksik değer."""
    specs = [(0, 14), (14, 15), (15, 16), (16, 19)] + ([(42, 45)] if extra else []) + [(45, 48)]
    names = ["SEQN", "elig", "mortstat", "ucod"] + (["permth_int"] if extra else []) + ["permth_exm"]
    return pd.concat([pd.read_fwf(f"{raw}/NHANES_{f}_MORT_2019_PUBLIC.dat", colspecs=specs, names=names,
                                  na_values=["."], dtype=str) for f in MORT_FILES]).apply(pd.to_numeric, errors="coerce")


def _strata_psu_variance(D, strata, psu):
    """D: gözlem × parametre katkı matrisi. Strata içinde PSU toplamlarının varyansı (n_h/(n_h−1) düzeltmeli)."""
    g = pd.DataFrame(D); g["h"] = np.asarray(strata); g["psu"] = np.asarray(psu)
    tot = g.groupby(["h", "psu"]).sum().reset_index()
    V = np.zeros((D.shape[1],) * 2)
    for _, gg in tot.groupby("h"):
        z = gg.drop(columns=["h", "psu"]).values; nh = len(z)
        if nh > 1:
            zc = z - z.mean(0); V += nh / (nh - 1) * zc.T @ zc
    df = len(tot) - tot.h.nunique()
    z_all = tot.drop(columns=["h", "psu"]).values
    return V, df, z_all.T @ z_all          # tasarıma dayalı V, serbestlik derecesi, yalnız-küme V


def svy_ols(formula, data, w="w6"):
    """Survey ağırlıklı doğrusal model (sandviç varyans, strata + PSU).
    Dönüş: DataFrame (index = model terimleri; sütunlar b, lo, hi, p). r.attrs['n'] = gözlem sayısı."""
    data = data.loc[data[w].notna() & (data[w] > 0)].copy()
    y, X = dmatrices(formula, data, return_type="dataframe"); dd = data.loc[y.index]; W = dd[w].values
    bread = np.linalg.inv(X.T.values @ (X.values * W[:, None]))
    beta = bread @ (X.T.values @ (W * y.values[:, 0])); e = y.values[:, 0] - X.values @ beta
    meat, df, _ = _strata_psu_variance(X.values * (W * e)[:, None], dd.SDMVSTRA.values, dd.SDMVPSU.values)
    V = bread @ meat @ bread; se = np.sqrt(np.diag(V)); q = stats.t.ppf(.975, df)
    r = pd.DataFrame({"b": beta, "lo": beta - q * se, "hi": beta + q * se,
                      "p": 2 * stats.t.sf(np.abs(beta / se), df)}, index=X.columns)
    r.attrs["n"] = len(y); r.attrs["df"] = df
    return r


def design_vcov(fitter, X, design):
    """Ağırlıklı lifelines Cox modeli için tasarıma dayalı varyans.
    X: modele giren veri; design: aynı index'li, SDMVSTRA ve SDMVPSU sütunlu DataFrame.
    Dönüş: (V, sütun adları, df, yalnız-küme V)."""
    U = fitter.compute_residuals(X, "score")                         # kişi başına skor artıkları (ağırlıklı)
    D = U.values @ fitter.variance_matrix_.loc[U.columns, U.columns].values
    V, df, Vcl = _strata_psu_variance(D, design.loc[U.index, "SDMVSTRA"].values, design.loc[U.index, "SDMVPSU"].values)
    return V, list(U.columns), df, Vcl


def design_cox(x, cov, terms, ev="ev", w="w", fit_options=None):
    """Survey ağırlıklı Cox modeli (lifelines) + tasarıma dayalı varyans, t dağılımlı %95 GA.
    x: t, ev, w, SDMVSTRA, SDMVPSU, terms ve cov sütunlarını içeren veri.
    fit_options: seyrek olaylarda yakınsama için ör. {"step_size": 0.3, "max_steps": 1000}.
    Dönüş: ({terim: (HR, alt, üst, p)}, n, olay sayısı)."""
    from lifelines import CoxPHFitter
    X = x[["t", ev, w] + list(terms) + list(cov)]
    kw = {"fit_options": fit_options} if fit_options else {}
    f = CoxPHFitter().fit(X, "t", ev, weights_col=w, **kw)
    V, cols, df, _ = design_vcov(f, X, x)
    q = stats.t.ppf(.975, df); out = {}
    for tm in terms:
        i = cols.index(tm); b = f.params_[tm]; se = np.sqrt(V[i, i])
        out[tm] = (np.exp(b), np.exp(b - q * se), np.exp(b + q * se), 2 * stats.t.sf(abs(b / se), df))
    return out, len(X), int(X[ev].sum())


def set_border(cell, side, size=8):
    """python-docx tablo hücresine ince siyah kenarlık (side: 'top' / 'bottom')."""
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    tcPr = cell._tc.get_or_add_tcPr(); b = tcPr.find(qn("w:tcBorders"))
    if b is None:
        b = OxmlElement("w:tcBorders"); tcPr.append(b)
    el = OxmlElement(f"w:{side}")
    for k, v in [("val", "single"), ("sz", str(size)), ("color", "000000")]:
        el.set(qn(f"w:{k}"), v)
    b.append(el)
