# --- Setup ----
# Pakete installieren (bei Bedarf auskommentieren)
install.packages("vegan")
install.packages("readr")
install.packages("dplyr")

library(readr)
library(dplyr)
library(vegan)

# DATA
geo_table    <- read_csv("Geographics/European_lat_long.csv")
pyl12_P67L   <- read_csv("tables/eco_data_pyl12_P67L.csv")
#pyl12_Q100R  <- read_csv("tables/eco_data_pyl12_Q100R.csv")
#pyl12_N98T   <- read_csv("tables/eco_data_pyl12_N98T.csv")
#pyl13_V102L  <- read_csv("tables/eco_data_pyl13_V102L.csv")

# IDs sicherstellen, dass sie gleiche Typen haben
geo_table <- geo_table %>% mutate(tg_ecotypeid = as.integer(tg_ecotypeid))
pyl12_P67L <- pyl12_P67L %>% mutate(eco_id = as.integer(eco_id))

# SNP-Werte setzen: 1 wenn eco_id vorkommt, sonst 0
geo_table <- geo_table %>%
  mutate(SNP = ifelse(tg_ecotypeid %in% pyl12_P67L$eco_id, 1, 0))


geo_vars <- geo_table[, c("eci_X", "eci_Y", "eci_Z")] 

adonis_result <- adonis2(geo_vars ~ factor(SNP), data = geo_table, method = "euclidean", permutations = 999)

print(adonis_result)

