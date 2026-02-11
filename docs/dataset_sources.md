# Dataset Sources

All datasets are open-source, free, and require no API key.

1. **FHFA House Price Index (Ogden-Clearfield, UT MSA)**
   - Provider: Federal Reserve Economic Data (FRED)
   - Series ID: `ATNHPIUS36260Q`
   - URL: https://fred.stlouisfed.org/graph/fredgraph.csv?id=ATNHPIUS36260Q

2. **BLS Local Area Unemployment Statistics - Employed Persons (Ogden-Clearfield, UT MSA)**
   - Provider: FRED (sourced from BLS)
   - Series ID: `LAUMT493626000000005`
   - URL: https://fred.stlouisfed.org/graph/fredgraph.csv?id=LAUMT493626000000005

3. **BLS Local Area Unemployment Statistics - Unemployed Persons (Ogden-Clearfield, UT MSA)**
   - Provider: FRED (sourced from BLS)
   - Series ID: `LAUMT493626000000004`
   - URL: https://fred.stlouisfed.org/graph/fredgraph.csv?id=LAUMT493626000000004

## Join Strategy
- **Join key:** Quarter start `date`.
- Monthly labor series are averaged to quarter-start periods (`QS`) and then joined with the quarterly HPI series.
