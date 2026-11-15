# 15_R_check.R — Python sonuçlarının R 'survey' paketiyle bağımsız kontrolü
#
# Kullanım (proje klasöründen, Terminal):
#   Rscript scripts/15_R_check.R output_crcys2021/analytic_dataset.csv raw exhibits
#
# Ne yapar?
#   1) Biyobelirteç modelleri  : svyglm  -> % fark (geometrik ortalama), ayarlanmış model
#   2) Mortalite (Model 2)     : svycoxph -> HR (tüm nedenli, kanser, kalp)
#   3) Sonuçları Python çıktılarıyla (figures/fig2_data.csv, exhibits/table2_mortality_hr.csv)
#      yan yana koyar ve farkı yazar  ->  exhibits/R_vs_Python.csv
# Gerekli paketler: install.packages(c("survey", "survival"))

suppressMessages({library(survey); library(survival)})
args <- commandArgs(trailingOnly = TRUE)
A <- args[1]; RAW <- args[2]; O <- args[3]
options(survey.lonely.psu = "adjust")

# ---------------------------------------------------------------------------
# 0) Veri ve survey tasarımı
# ---------------------------------------------------------------------------
d <- read.csv(A)
d <- d[!is.na(d$w6), ]
d$grp   <- factor(d$grp, levels = c("Negative", "MGIP", "MGUS"))
d$race  <- factor(d$race); d$cycle <- factor(d$cycle)
d$cc    <- complete.cases(d[, c("egfr", "htn", "dm", "cvd")])     # kovaryatlar tam mı

# Tasarım: PSU (id), strata, ağırlık. nest=TRUE: PSU numaraları strata içinde tekrar ediyor.
des <- svydesign(id = ~SDMVPSU, strata = ~SDMVSTRA, weights = ~w6, nest = TRUE, data = d)
DF  <- degf(des)                                  # serbestlik derecesi = PSU − strata (44)
cat("Survey df:", DF, "\n")

# ---------------------------------------------------------------------------
# 1) Biyobelirteçler: ln(biyobelirteç) ~ grup + kovaryatlar
# ---------------------------------------------------------------------------
cov <- "age + I(age^2) + female + race + log(egfr) + htn + dm + cvd + cycle"
bm  <- c(SSTNT = "hs-cTnT (Roche)", SSTNIA = "hs-cTnI (Abbott)", SSTNIS = "hs-cTnI (Siemens)",
         SSTNIO = "hs-cTnI (Ortho)", SSBNP = "NT-proBNP")
out <- list()
for (v in names(bm)) {
  y   <- paste0("ln_", v)
  sub <- subset(des, cc & !is.na(get(y)))                       # alt küme (domain) analizi
  m   <- svyglm(as.formula(paste(y, "~ grp +", cov)), design = sub)
  for (g in c("MGIP", "MGUS")) {
    k  <- paste0("grp", g)
    b  <- coef(m)[k]; se <- SE(m)[k]; q <- qt(0.975, degf(sub))
    out[[length(out) + 1]] <- data.frame(analysis = "Biomarker % difference", outcome = bm[[v]], group = g,
      R_est = 100 * (exp(b) - 1), R_lo = 100 * (exp(b - q * se) - 1), R_hi = 100 * (exp(b + q * se) - 1))
  }
}

# ---------------------------------------------------------------------------
# 2) Mortalite: NDI dosyalarını oku, Model 2 svycoxph
# ---------------------------------------------------------------------------
mort <- do.call(rbind, lapply(c("1999_2000", "2001_2002", "2003_2004"), function(f)
  read.fwf(file.path(RAW, paste0("NHANES_", f, "_MORT_2019_PUBLIC.dat")),
           widths = c(14, 1, 1, 3, -26, 3), na.strings = ".",
           col.names = c("SEQN", "elig", "mortstat", "ucod", "permth_exm"))))
mort[] <- lapply(mort, function(x) as.numeric(trimws(x)))
s <- merge(d, mort, by = "SEQN")
s <- s[s$elig %in% 1 & !is.na(s$permth_exm) & s$permth_exm > 0, ]
s$t     <- s$permth_exm / 12
s$cause <- ifelse(s$mortstat == 1, ifelse(s$ucod %in% 1, 1, ifelse(s$ucod %in% 2, 2, 3)), 0)
s$age10 <- s$age / 10; s$age2 <- (s$age - 60)^2 / 100
dm_des  <- svydesign(id = ~SDMVPSU, strata = ~SDMVSTRA, weights = ~w6, nest = TRUE, data = s)
sub     <- subset(dm_des, cc)

for (o in list(c("All-cause", "all"), c("Cancer", "2"), c("Heart disease", "1"))) {
  ev <- if (o[2] == "all") "I(cause > 0)" else paste0("I(cause == ", o[2], ")")
  f  <- as.formula(paste0("Surv(t, ", ev, ") ~ grp + age10 + age2 + female + race + cycle + ",
                          "log(egfr) + htn + dm + cvd"))
  m  <- svycoxph(f, design = sub)
  q  <- qt(0.975, degf(sub))
  for (g in c("MGIP", "MGUS")) {
    k <- paste0("grp", g); b <- coef(m)[k]; se <- SE(m)[k]
    out[[length(out) + 1]] <- data.frame(analysis = "Mortality HR, Model 2", outcome = o[1], group = g,
      R_est = exp(b), R_lo = exp(b - q * se), R_hi = exp(b + q * se))
  }
}
r <- do.call(rbind, out)

# ---------------------------------------------------------------------------
# 3) Python ile karşılaştır
# ---------------------------------------------------------------------------
f2 <- read.csv("figures/fig2_data.csv"); f2 <- f2[f2$model == "Adjusted", ]
t2 <- read.csv(file.path(O, "table2_mortality_hr.csv")); t2 <- t2[t2$Model == "Model 2", ]
r$Py_est <- NA; r$Py_lo <- NA; r$Py_hi <- NA
for (i in seq_len(nrow(r))) {
  if (r$analysis[i] == "Biomarker % difference") {
    p <- f2[f2$biomarker == r$outcome[i] & f2$group == r$group[i], ]
    r[i, c("Py_est", "Py_lo", "Py_hi")] <- 100 * (unlist(p[, c("r", "lo", "hi")]) - 1)
  } else {
    p <- t2[t2$Outcome == r$outcome[i] & t2$Group == r$group[i], ]
    r[i, c("Py_est", "Py_lo", "Py_hi")] <- unlist(p[, c("HR", "CI.low", "CI.high")])
  }
}
r$diff_est <- r$R_est - r$Py_est
num <- sapply(r, is.numeric); r[num] <- round(r[num], 2)
write.csv(r, file.path(O, "R_vs_Python.csv"), row.names = FALSE)
print(r[, c("outcome", "group", "R_est", "R_lo", "R_hi", "Py_est", "Py_lo", "Py_hi", "diff_est")], row.names = FALSE)
cat("\nKaydedildi:", file.path(O, "R_vs_Python.csv"), "\n")
cat(R.version.string, "| survey", as.character(packageVersion("survey")),
    "| survival", as.character(packageVersion("survival")), "\n")
