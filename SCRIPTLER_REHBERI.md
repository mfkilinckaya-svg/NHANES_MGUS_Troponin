# NHANES MGUS–Troponin çalışması · Scriptler rehberi

Bu dosya, `scripts/` klasöründeki her scriptin ne yaptığını, neyi okuyup neyi ürettiğini
ve makalenin hangi bölümünü beslediğini anlatır.

---

## Genel akış

```
raw/ (NHANES ham dosyaları)
   │
   ▼
01  Birleştirme + tanımlar ──► analytic_dataset.csv   (bütün analizlerin ortak girdisi)
   │
   ├─► 02  Assay oranları (LoQ)              ─┐
   ├─► 03  Ağırlıklı modeller + mortalite     │
   ├─► 04  Neden-spesifik ölüm                │  sonuç dosyaları (.md)
   ├─► 05  Sağlamlık analizleri               │  output_crcys2021/
   ├─► 06  IPW + Fine–Gray                    │
   ├─► 08  NHANES eşikleriyle yükseklik       │
   ├─► 09  EXENT duyarlılık analizleri       ─┘
   │
   ├─► 07  Figure 2 ve 3                       ──► figures/
   └─► 10  Table 1, Table 2, Figure 1, Figure 4 verileri ──► exhibits/
```

**Önemli:** 01 her zaman ilk çalışır. Diğer bütün scriptler 01'in ürettiği
`analytic_dataset.csv` dosyasını kullanır.

---

## Klasörler

| Klasör | İçerik |
|---|---|
| `raw/` | CDC'den indirilen NHANES dosyaları (.xpt) ve mortalite dosyaları (.dat). Hiç değiştirilmez. |
| `scripts/` | Analiz scriptleri (01–10). |
| `output_crcys2021/` | **Ana analiz** sonuçları (eGFR: CKD-EPI 2021 kreatinin–sistatin C). |
| `output_cys2012/` | Duyarlılık analizi sonuçları (eGFR: CKD-EPI 2012 yalnız sistatin C). |
| `figures/` | Figure 2 ve 3 (TIFF + PNG önizleme) ve verileri (CSV). |
| `exhibits/` | Table 1, Table 2, Figure 1, Figure 4 için veri dosyaları (CSV). |
| `literature/` | Kaynak makaleler (PDF). |
| `output/` | İlk deneme (ağırlıksız); artık kullanılmıyor. |

---

## Scriptler tek tek

### 01_merge_describe.py — Veriyi birleştirme ve değişkenleri tanımlama
**Ne yapar?**
- NHANES dosyalarını okur: kütle spektrometrisi (SSMGMS), troponinler (SSTROP),
  NT-proBNP (SSBNP), sistatin C (SSCARD), kreatinin (LAB18/L40), demografi (DEMO),
  anketler (BPQ, DIQ, MCQ).
- Hepsini kişi numarasıyla (SEQN) birleştirir.
- Değişkenleri tanımlar:
  - Gruplar: MS-negatif / MGIP (0,015–<0,2 g/L) / MS-MGUS (≥0,2 g/L)
  - Baskın pikin ağır zinciri (IgG/IgA/IgM) ve hafif zinciri (kappa/lambda)
  - eGFR: CKD-EPI 2021 kreatinin–sistatin C (1999–2000 kreatinini Selvin 2007'ye göre düzeltilir)
  - Hipertansiyon, diyabet, kardiyovasküler hastalık
  - Biyobelirteçlerin logaritması (ln)
  - Survey ağırlığı: WTSSCB2Y / 3
- İlk tanımlayıcı tabloları ve keşif amaçlı modelleri yazar.

**Girdi:** `raw/` · **Çıktı:** `analytic_dataset.csv`, `01_results.md`
**Makalede:** Methods (tanımlar), Results'ın ilk paragrafı.
**Not:** `EGFR=cys2012` ortam değişkeniyle çalıştırılırsa eski sistatin C denklemini kullanır.

---

### 02_loq_sensitivity.py — Assay oranları, ölçüm sınırına göre
**Soru:** M-protein varsa iki troponin assay'i birbirine göre farklı mı ölçüyor?
**Ne yapar?** Altı assay çifti için ln(A/B) oranını gruplara göre karşılaştırır.
Analizi yalnızca yorum kodu 0 (ölçülebilir) olan sonuçlarla tekrarlar.
**Model:** Lineer regresyon, robust (HC3) standart hata, ağırlıksız.
**Çıktı:** `02_loq_sensitivity.md` · **Makalede:** ilk keşif; asıl LoQ analizi 05'te.

---

### 03_weighted_mortality.py — Survey ağırlıklı modeller ve mortalite
**Ne yapar?**
1. Biyobelirteç modelleri: ln(biyobelirteç) ~ grup + düzeltme değişkenleri.
   Survey ağırlıklı; güven aralıkları strata ve PSU'yu hesaba katan
   Taylor linearizasyonuyla (`svy_ols` fonksiyonu).
2. Ağırlıklı yükseklik oranları (hs-cTnT ≥14 ng/L, NT-proBNP ≥125 ng/L).
3. Mortalite: ağırlıklı Cox modelleri, Model 1 → 2 → 3.
4. MG durumu × NT-proBNP birleşik analizi.

**Çıktı:** `03_weighted_mortality.md` · **Makalede:** Results (biyobelirteçler, mortalite), Table 2.

---

### 04_cause_specific.py — Ölüm nedenlerine göre analiz
**Ne yapar?** Her ölüm nedeni (kalp, kanser, KOAH, inme, Alzheimer, diyabet,
pnömoni, böbrek, diğer) için ayrı Cox modeli kurar.
**Çıktı:** `04_cause_specific.md` · **Makalede:** ilk sürüm; son hali 05'te.

---

### 05_robustness.py — Sağlamlık analizleri
**Ne yapar?**
- **5a:** Cox modellerinde tam design-based varyans (strata + PSU).
- **5b:** Orantılı tehlike varsayımı testi (Schoenfeld) ve 10. yılda bölünmüş HR'ler.
- **5c:** Neden-spesifik ölümler + çoklu test düzeltmesi (Benjamini–Hochberg, FDR).
- **5d:** Assay oranları, NHANES dökümantasyonundaki **gerçek LoQ** değerleriyle
  (TnT 6, Abbott 2,3, Siemens 2,5, Ortho 1,23 ng/L) ve 2×LoQ ile.

**Çıktı:** `05_robustness.md` · **Makalede:** Results (assay agreement, mortalite), Supplemental tables.

---

### 06_finegray_ipw.py — Eksik veri ve rekabet eden riskler
**Ne yapar?**
- **6a, IPW:** 9.145 kişide "analize girdi mi?" lojistik modeli kurar,
  girme olasılığının tersini ağırlık olarak kullanır.
- **6b:** Biyobelirteç modellerini IPW ile ve "gerçekten negatif" (hiç piki olmayan)
  referans grubuyla tekrarlar.
- **6c, Fine–Gray:** Kanser ve kalp ölümü için rekabet eden riskleri hesaba katan
  alt dağılım HR'leri (Geskus ağırlıklandırması).

**Çıktı:** `06_finegray_ipw.md` · **Makalede:** Sensitivity analyses. **Süre:** 2–3 dakika.

---

### 07_figures.py — Figure 2 ve Figure 3
**Ne yapar?**
- **Figure 2:** 5 biyobelirteç × 2 grup; düzeltmesiz ve düzeltilmiş % farklar (forest plot).
- **Figure 3:** 6 assay çifti; MS-MGUS'ta oran farkı, tüm sonuçlar ve LoQ üstü.

**Çıktı:** `figures/Figure2.tiff`, `Figure3.tiff` (600 dpi), PNG önizlemeler,
`fig2_data.csv`, `fig3_data.csv` (şekli kendin çizmek için veriler).

---

### 08_elevation_nhanes_url.py — NHANES eşikleriyle yükseklik
**Ne yapar?** Dört troponin assay'i için, McEvoy 2023'ün NHANES'ten türettiği
cinsiyete özgü 99. persentil eşiklerinin üstündeki kişilerin oranını hesaplar
(ağırlıklı oran + düzeltilmiş yüzde puanı farkı).
**Çıktı:** `08_elevation_nhanes_url.md` · **Makalede:** Results, Supplemental Table 1.

---

### 09_exent_loq_sensitivity.py — EXENT'e özgü duyarlılık analizleri
**Ne yapar?** Nevejan 2026'daki verifikasyon bulgularına dayanarak:
- MGIP'i baskın izotipe göre böler (IgM ve IgM dışı).
- Glikozillenmiş (kütle kaymalı) piki olanları çıkarır.

**Çıktı:** `09_exent_loq_sensitivity.md` · **Makalede:** Sensitivity analyses.

---

### 10_exhibit_data.py — Tablo ve şekil verileri
**Ne yapar?** Senin çizeceğin exhibit'lerin sayılarını hesaplar:
- `table1_characteristics.csv`: gruplara göre ağırlıklı özellikler
- `table2_mortality_hr.csv`: Model 1, 2, 3 için HR'ler
- `figure1_flow.csv`: akış şemasının sayıları
- `figure4_cumulative_incidence.csv`: kanser ve kalp ölümü kümülatif insidansı
  (Aalen–Johansen, düzeltmesiz; **dikkat:** yaş farkını yansıtır)

**Çıktı:** `exhibits/`

---

## Kurulum (yalnızca bir kez)

Python kütüphaneleri projeye özel bir **sanal ortama** (`.venv`) kurulur;
bilgisayardaki başka hiçbir şeye dokunmaz.

```
cd ~/Documents/NHANES_MGUS_Troponin
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Kontrol:
```
python -c "import pandas, numpy, scipy, statsmodels, lifelines; print('Tamam')"
```

**Not (Python 3.14):** `requirements.txt` başta sabit sürümler içeriyordu (örneğin
scipy 1.15.3). Bu sürümlerin Python 3.14 için hazır paketi olmadığından kurulum
"metadata-generation-failed" hatasıyla durdu. Sürüm numaraları kaldırıldı; artık pip
her Python sürümüne uygun en yeni sürümleri kurar. Sürüm farkı sonuçları değiştirmez
(aşağıdaki doğrulama kaydına bakın).

Makaledeki yazılım sürümleri için:
```
pip freeze > requirements_lock.txt
```

---

## Nasıl çalıştırılır?

Her oturumun başında:
```
cd ~/Documents/NHANES_MGUS_Troponin
source .venv/bin/activate
```

Her şeyi baştan:
```
bash run_all.sh
```

Tek bir script (örnek):
```
python scripts/10_exhibit_data.py output_crcys2021/analytic_dataset.csv raw exhibits
```

---

## Yöntem sözlüğü (kısa) — ayrıntılı açıklamalar dosyanın sonunda

| Terim | Kısaca |
|---|---|
| Survey ağırlığı | Fazla örneklenen grupları düzelterek sonucu ABD nüfusuna genelleştirir. |
| Taylor linearizasyonu | Strata ve PSU yapısını hesaba katan doğru standart hata. |
| ln-dönüşümü | Çarpık dağılımı simetrikleştirir; katsayı "% fark" olarak okunur. |
| HC3 | Varyansı gruplar arasında eşit olmayan veriler için robust standart hata. |
| Cox modeli / HR | Ölüm hızının gruplar arasındaki oranı. |
| Fine–Gray | Diğer ölüm nedenlerini rekabet eden risk olarak hesaba katan model. |
| IPW | Eksik veriye bağlı seçilim yanlılığını düzeltmek için ağırlıklandırma. |
| FDR (Benjamini–Hochberg) | Çok sayıda testte yanlış pozitifleri sınırlayan düzeltme. |
| LoQ | Ölçüm sınırı; altındaki değerler güvenilir değildir. |
| Aalen–Johansen | Rekabet eden riskler varken kümülatif insidans hesabı. |

---

## Değişiklik ve doğrulama kaydı

| Tarih | Ne yapıldı |
|---|---|
| 14.11.2026 | 01–07 yazıldı; ana analiz CKD-EPI 2021 eGFR ile, duyarlılık CKD-EPI 2012 sistatin C ile. |
| 14.11.2026 | 08 (NHANES eşikleriyle yükseklik) ve 09 (EXENT duyarlılık) eklendi. |
| 14.11.2026 | 10 (Table 1, Table 2, Figure 1, Figure 4 verileri) eklendi. Figure 4 eğrilerinde ağırlığı eksik 15 kişi çıkarıldı. |
| 14.11.2026 | `run_all.sh` güncellendi: artık 01–10'un hepsini sırayla çalıştırıyor. |
| 14.11.2026 | `requirements.txt`'den sabit sürümler kaldırıldı (Python 3.14 uyumluluğu). |
| 14.11.2026 | **Bağımsız doğrulama:** Yazarın Mac'inde (Python 3.14.7, güncel kütüphane sürümleri) 10_exhibit_data.py çalıştırıldı; Table 1'in bütün değerleri analiz ortamındaki sonuçlarla birebir aynı çıktı. |

**Bekleyen:** Tüm analizin (`bash run_all.sh`) yazarın bilgisayarında çalıştırılması ve
ana modellerin R `survey` paketiyle (svyglm, svycoxph) tekrarlanması.

## 11_table1_docx.py — Table 1'i Word tablosuna çevirir (14 Kasım 2026)
- Girdi: `exhibits/table1_characteristics.csv` (10 numaralı script üretir). Çıktı: `exhibits/Table1.docx`.
- Komut: `python scripts/11_table1_docx.py exhibits/table1_characteristics.csv exhibits/Table1.docx`
- Satırların sırası ve adları scriptteki `layout` listesinde, başlık ve dipnot `title` / `footnote` değişkenlerinde. Değişiklikleri Word'de değil burada yap; analiz yenilenince tablo kendiliğinden güncellenir.
- Stil: Times New Roman 10 pt, dikey çizgi yok, sadece başlığın üstü/altı ve tablonun sonu çizgili (Clin Chem tarzı).
- Gerekli paket: `python-docx` (requirements.txt'e eklendi).

### Değişiklik kaydı
- 10_exhibit_data.py: "Lambda light chain" satırı kappa / lambda / not reported diye üçe bölündü. MGIP'lerin %90,6'sında hafif zincir raporlanmamış (çoğu IgM). Discussion'da kullanılacak.
- 10_exhibit_data.py (Table 2): güven aralıkları artık **survey tasarımına dayalı varyansla** (Taylor, strata + PSU, t dağılımı, df = PSU − strata) hesaplanıyor; `design_cox` fonksiyonu. Önceki sürüm yalnızca küme-robust SE kullanıyordu (yedek: `scripts/10_exhibit_data.py.bak_robustSE`). Model 2 sonuçları artık 05_robustness.py ve makale metniyle birebir aynı. Model 3 tüm nedenli: 1.17 (1.02–1.33) — makale metnindeki 1.04–1.31 güncellenecek.

## 12_figure4_forest.py — Figure 4 forest plot (14 Kasım 2026)
- Komut: `python scripts/12_figure4_forest.py exhibits/table2_mortality_hr.csv output_crcys2021/06_finegray_ipw.md figures`
- Mavi daire: ağırlıklı Cox HR (Model 2, tasarıma dayalı varyans). Turuncu elmas: Fine–Gray alt-dağılım HR (rekabet eden riskler; sadece kanser ve kalp ölümü).
- Fine–Gray güven aralıkları 06'daki SE ile t dağılımına (df = 87 PSU − 43 strata = 44) çevrildi; Cox ile aynı kural.
- Çıktılar: `figures/Figure4_forest.tiff` (600 dpi), `figures/Figure4_forest_preview.png`, `exhibits/figure4_forest_data.csv`.
- Renk/şekil/eksen ayarları scriptin "4) Çizim" bölümünde (COL, MRK, set_xlim).

## 13_figure1_flow.py — Figure 1 akış şeması (14 Kasım 2026)
- Komut: `python scripts/13_figure1_flow.py exhibits/figure1_flow.csv figures`
- Tüm sayılar `exhibits/figure1_flow.csv`'den gelir (10_exhibit_data.py üretir; sütunlar key, label, n). Elle sayı yazılmaz.
- Kutuların yeri `box(x, y, genişlik, yükseklik, metin)` çağrılarında; eksen 0–100 birim.

## 07_figures.py güncellemesi (14 Kasım 2026)
- Figure 2 ve 3 renklendirildi (Figure 4 ile aynı mavi; gri = karşılaştırma), font Arial, "MS-negative" yerine "no M-protein".
- **Figure 3 artık survey ağırlıklı + tasarıma dayalı varyans** (önceden ağırlıksız HC3). fig3_data.csv'ye BH-FDR q eklendi. Eski sürüm: `07_figures.py.bak_unweighted`.
- Yeni sonuçlar (MS-MGUS vs M-protein yok): ≥LoQ alt kümede hiçbir oran FDR sonrası anlamlı değil (en büyük: Abbott/Siemens +5.8%, 95% CI +0.7 to +11.2, q = 0.15). Sınırsız (>0): Siemens/TnT −11.2% (q = 0.002), Abbott/Siemens +9.5% (q = 0.04), Siemens/Ortho −13.3% (q = 0.04). Makale metnindeki eski (ağırlıksız) oran sayıları güncellenecek.

## 14_table2_docx.py — Table 2 Word tablosu (14 Kasım 2026, Muhammed oluşturdu)
- Komut: `python scripts/14_table2_docx.py exhibits/table2_mortality_hr.csv exhibits/Table2.docx`
- Uzun CSV (sonlanım × model × grup) `pivot_table` ile geniş tabloya çevrilir: satır = sonlanım/grup, sütun = Model 1–3.
- Model sütunlarını azaltmak için `models` ve `widths` listelerini birlikte değiştir.

## 15_R_check.R — R ile bağımsız kontrol (14 Kasım 2026)
- Komut: `Rscript scripts/15_R_check.R output_crcys2021/analytic_dataset.csv raw exhibits`
- R `survey` paketi: `svydesign(id=~SDMVPSU, strata=~SDMVSTRA, weights=~w6, nest=TRUE)`, `svyglm` (biyobelirteçler), `svycoxph` (mortalite, Model 2). Alt kümeler `subset(design, ...)` ile (domain analizi).
- Çıktı: `exhibits/R_vs_Python.csv` (R ve Python yan yana).
- Test sonucu (R 4.5.3, survey 4.5): biyobelirteç % farkları ve güven aralıkları Python ile 2 ondalığa kadar **birebir aynı**. Cox HR'lar aynı; güven aralıkları çok az farklı (ör. kanser MS-MGUS R 1.24–2.23, Python 1.21–2.28) — svycoxph varyansı farklı bir doğrusallaştırma kullanıyor; sonuç yorumu değişmiyor.
- 14 Kasım 2026: Muhammed kendi Mac'inde çalıştırdı (R 4.6.1, survey 4.5, survival 3.8.12) — sonuçlar test ile aynı. Methods'a replikasyon cümlesi eklendi.
- 14 Kasım 2026: Terim birliği — tüm tablo ve şekillerde referans grup "MS-negative" (no M-protein peak quantifiable at ≥0.015 g/L). "No M-protein" kaldırıldı (3974 kişinin 767'sinde ölçüm sınırı altı pik var).

## 15 Kasım 2026 — hata kontrolü
- 04_cause_specific.py: yaş ölçeklenmemişti (age, age²). Seyrek nedenlerde (influenza/pnömoni) model yakınsamamış, HR 1.11 gibi yanlış bir sonuç vermişti (log-likelihood daha kötü). Ölçekli yaşa geçildi (age/10, (age−60)²/100) → MGIP influenza/pnömoni HR 2.42 (1.45–4.03); 05'teki tasarıma dayalı sonuçla (2.42; 1.33–4.42) aynı. Diyabet ve böbrek nedenleri yakınsamıyor (az olay) → raporlanmıyor. Yedek: 04_cause_specific.py.bak_rawage.
- Metindeki "nor did hs-cTnI by any assay" yanlış: Abbott hs-cTnI MGIP'te +4.1% (+0.1 to +8.2), nominal anlamlı. Düzeltilecek.

## 16_reviewer_analyses.py — eleştiri sonrası ek analizler (15 Kasım 2026)
- Komut: `python scripts/16_reviewer_analyses.py output_crcys2021/analytic_dataset.csv raw output_crcys2021` → `output_crcys2021/16_reviewer_analyses.md`
- 01'e yeni değişkenler eklendi: kotinin (LAB06, L06_B, L06COT_C), sigara (SMQ), BMI (BMX), eğitim ve PIR (DEMO), yalnızca kreatinin eGFR (egfr_cr2021). Sigara = anket, kotinin >10 ng/mL ise "current".
- Bölümler: A yaşam tarzı ayarı · B ilk 2 yıl dışlama · C kreatinin eGFR · D daha klinik MS-MGUS tanımları (tek pik, ≥0,5 g/L) · E assay oranları (n, ortalama log konsantrasyon, IgG, 2×LoQ) · F Kavsak & Ma 2024 uyumsuzluk tanımı (tüm SSTROP_A'da %1,30'u birebir veriyor) · G hafif zincir n.
- Cox: seyrek olaylarda yakınsama için step_size 0.3.

## 17_supplement.py — Ek tablolar (15 Kasım 2026)
- Komut: `python scripts/17_supplement.py output_crcys2021/analytic_dataset.csv raw output_crcys2021 exhibits` → `exhibits/Supplement.docx` (yatay sayfa) + `exhibits/supplement_S*.csv`
- S1 yükseklik (08'den), S2 assay oranları + uyumsuzluk (16'dan), S3 nedene özgü ölüm, dönem HR, Schoenfeld (05'ten), S4 duyarlılık özeti (burada 16'nın fonksiyonlarıyla tek tip yöntemle yeniden hesaplanır).
- Tek pikli kalp HR'ında R'ın daha geniş aralığı (0.97–2.03) elle yazılır (Methods kuralı).

## Yöntem sözlüğü — makalede kullanılan istatistik yöntemleri (hakem sorarsa)

**Survey ağırlıkları (WTSSCB2Y/3).** NHANES herkesi eşit olasılıkla seçmez; her katılımcı ABD nüfusunda kaç kişiyi temsil ettiğini gösteren bir ağırlık taşır. 3 döngü birleştiği için ağırlık 3'e bölünür. Tahminler (yüzde, ortalama, HR) bu ağırlıklarla hesaplanır ki sonuç ABD nüfusuna genellenebilsin.

**Tasarıma dayalı varyans (Taylor doğrusallaştırma).** NHANES kişileri tek tek değil, bölgeler (PSU) halinde ve katmanlar (strata) içinde seçer; aynı bölgedeki kişiler birbirine benzer. Standart formüller bunu görmez ve güven aralığını olduğundan dar verir. Biz her kişinin tahmine katkısını PSU'larda toplayıp, aynı strata içindeki PSU'lar arasındaki farktan varyansı hesaplıyoruz. Serbestlik derecesi = PSU sayısı − strata sayısı = 87 − 43 = 44; güven aralığı normal dağılım (1,96) yerine t dağılımıyla (≈2,015). Kod: `nhanes_tools.py` → `svy_ols`, `design_cox`. R'daki karşılığı: `svydesign` + `svyglm` / `svycoxph`.

**Geometrik ortalamada % fark.** Troponin ve NT-proBNP sağa çarpık dağılır; log alınarak modellenir. Log ölçekteki katsayı b ise, gruplar arası fark (e^b − 1) × 100 = %'dir. "+8,7%" = MS-MGUS'ta geometrik ortalama %8,7 daha yüksek.

**Doğrusal olasılık modeli.** 0/1 sonuç (ör. 99. persentil üstü mü?) için doğrusal regresyon; katsayı doğrudan "yüzde puan farkı" verir. Lojistik regresyonun odds oranına göre yorumu daha kolaydır.

**Log oran (assay oranı).** İki yöntemin aynı örnekteki sonuçlarının oranı, log(A) − log(B). Gruplar arasında bu oran farklıysa, bir yöntem diğerine göre "kaymış" demektir (interferans şüphesi).

**LoD / LoQ.** LoD (saptama sınırı): sıfırdan ayırt edilebilen en düşük değer. LoQ (ölçüm sınırı): kabul edilebilir impresizyonla (genelde CV ≤%10–20) ölçülebilen en düşük değer. LoQ altında iki yöntemin oranı güvenilir değildir; birincil analiz bu yüzden ≥LoQ.

**Uyumsuzluk (Kavsak & Ma 2024).** Ortho/Abbott ve Ortho/Siemens kat farkının ikisi de <0,33 veya >2,0 ise, ve her çiftte en az bir sonuç >10 ng/L ise örnek "analitik olarak uyumsuz" sayılır. Tanımı doğruladık: tüm NHANES örneklerinde (n=19 026) yayındaki %1,3'ü birebir veriyor.

**Cox modeli, HR.** Zamana kadar olay (ölüm) modeli. HR 1,66 = herhangi bir anda ölüm hızı 1,66 kat. Nedene özgü (cause-specific) HR: yalnız o nedenle ölüm olay sayılır, diğer nedenlerle ölenler o anda sansürlenir.

**Orantılı tehlikeler varsayımı ve Schoenfeld testi.** Cox modeli HR'ın takip boyunca sabit olduğunu varsayar. Schoenfeld artıkları her ölüm anında ölen kişinin grup durumunun modelin beklentisinden farkıdır; HR sabitse bu artıklar zamana karşı yatay dağılır, eğim varsa test anlamlı çıkar. Bizde MS grubu için P ≥0,19 (varsayım bozulmuyor). Kaynak: Grambsch & Therneau, Biometrika 1994.

**Dönem (landmark) HR'ları.** Takibi 0–10 yıl ve >10 yıl diye bölüp HR'ı ayrı hesaplamak; etkinin zamanla değişip değişmediğini gösterir (tüm nedenler: 1,33 → 1,05).

**Rekabet eden riskler, Fine–Gray modeli.** Kanserden ölen biri artık kalpten ölemez. Fine–Gray modeli "bu nedenle ölmüş olma olasılığı" (kümülatif insidans) üzerinden alt-dağılım HR'ı verir; diğer nedenlerle ölenler risk kümesinde ağırlıklı olarak kalır. Survey ağırlığı × sansür ters olasılık ağırlığı ile genişletilmiş veride çalıştırıldı (Geskus 2011).

**Ters olasılık ağırlıklandırması (IPW).** Serum örneği olmayan ya da verisi eksik olanların dışlanması seçim yanlılığı yaratabilir. Dahil edilme olasılığı lojistik modelle tahmin edilir; ağırlık = 1 / olasılık. Az temsil edilen kişiler daha fazla ağırlık alır. Bizde ağırlıklar 0,92–1,17, yani seçim çok az; sonuçlar değişmedi.

**Benjamini–Hochberg yanlış keşif oranı (FDR), q değeri.** Çok sayıda test yapınca bazıları şans eseri anlamlı çıkar. BH yöntemi P değerlerini sıralayıp düzeltir; q < 0,05 ise "anlamlı bulguların en fazla %5'i yanlış pozitif" denir. Bonferroni'den daha az katıdır.

**Heterojenlik testi (Wald).** İki alt grubun (tek pikli / çok pikli MS-MGUS) HR'ı aynı modelde tahmin edilir; log HR farkı / farkın standart hatası ile test edilir. P = 0,11 → iki grup arasında anlamlı fark yok.

**Duyarlılık analizi.** Ayrı bir test değil; aynı model, farklı bir varsayımla (farklı eGFR denklemi, farklı tanım, farklı ağırlık) yeniden çalıştırılır. Sonuç benzer kalırsa bulgu o varsayıma "duyarlı değil" denir.

## nhanes_tools.py — ortak yapı taşları (15 Kasım 2026)
Hesaplama yöntemlerinin **tek kaynağı**. Diğer scriptler fonksiyonları buradan çağırır; bir yöntem burada değişirse her yerde değişir.
| Fonksiyon | Ne yapar | Kullanan scriptler |
|---|---|---|
| `read_mortality(raw)` | NCHS 2019 mortalite dosyalarını okur | 03, 04, 05, 06, 09, 10, 16 |
| `svy_ols(formula, data, w)` | Survey ağırlıklı doğrusal model, tasarıma dayalı varyans | 03, 06, 07, 08, 09, 16, 17 |
| `design_vcov(fitter, X, design)` | Ağırlıklı Cox için tasarıma dayalı varyans matrisi | 05 (ve design_cox içinde) |
| `design_cox(x, cov, terms, …)` | Survey ağırlıklı Cox + t dağılımlı %95 GA | 10, 16, 17 |
| `set_border(cell, side)` | Word tablolarında kenarlık | 11, 14, 17 |

Doğrulama: düzenlemeden önce ve sonra tüm analiz baştan çalıştırıldı; 32 metin çıktısının (output_*/*.md, *.csv; exhibits/*.csv; figures/*.csv) **tamamı bayt bayt aynı** (md5). Düzenleme öncesi scriptler: `scripts/_pre_refactor/` (GitHub'a konmayacak).
Not: 03, 04, 06 ve 09'daki bazı Cox modelleri hâlâ küme-robust SE kullanıyor (çıktı dosyalarında belirtildi); makalede raporlanan HR'ların tamamı tasarıma dayalı varyansla (10, 16, 17) ya da 12'de t-dağılımına çevrilerek verilir.
