# Distribution & Counts Report

Source files: `us-tx.json` (Texas POIs) and `tw.json` (Taiwan POIs).  
Schema per record: `name, name_alt, address, lat, lon, category, seasonality`.


## us-tx  —  31,190 records

**Missing values per field:** `name`=0, `name_alt`=27,818, `address`=0, `lat`=0, `lon`=0, `category`=0, `seasonality`=0, `original_category`=30,890, `category_top`=0, `city`=1,024

### Numeric distributions (lat, lon)

| field | n | mean | std | min | p25 | median | p75 | max | skew | kurtosis | D'Agostino p | normal @5%? |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `lat` | 31,190 | 31.9137 | 1.7794 | 25.8784 | 30.2583 | 32.6755 | 33.0214 | 36.4983 | -0.674 | 0.302 | 1.59e-67 | no |
| `lon` | 31,190 | -97.1344 | 1.9491 | -106.6527 | -97.5995 | -96.8298 | -95.7701 | -93.6033 | -1.547 | 3.431 | 0.00e+00 | no |

- `lat` is **left-skewed (negative)** (skew=-0.674, kurtosis=0.302). D'Agostino normality p=1.59e-67 → rejects normality at α=0.05.

- `lon` is **highly left-skewed** (skew=-1.547, kurtosis=3.431). D'Agostino normality p=0.00e+00 → rejects normality at α=0.05.

![us-tx lat hist](charts/us-tx_lat_hist.png)
![us-tx lon hist](charts/us-tx_lon_hist.png)
![us-tx scatter](charts/us-tx_scatter.png)

### Categories

- Unique specific categories: **135**, unique top-level categories: **17**

**Top-level category counts (full):**

| category | count | % |
|---|---:|---:|
| `amenity` | 13,134 | 42.1% |
| `leisure` | 4,807 | 15.4% |
| `shop` | 4,588 | 14.7% |
| `office` | 2,991 | 9.6% |
| `tourism` | 2,872 | 9.2% |
| `craft` | 754 | 2.4% |
| `aeroway` | 379 | 1.2% |
| `club` | 300 | 1.0% |
| `healthcare` | 300 | 1.0% |
| `landuse` | 300 | 1.0% |
| `public_transport` | 232 | 0.7% |
| `highway` | 169 | 0.5% |
| `natural` | 136 | 0.4% |
| `historic` | 89 | 0.3% |
| `railway` | 82 | 0.3% |
| `emergency` | 51 | 0.2% |
| `barrier` | 6 | 0.0% |

**Top-15 specific categories:**

| category | count | % |
|---|---:|---:|
| `amenity=atm` | 300 | 1.0% |
| `amenity=bank` | 300 | 1.0% |
| `amenity=bar` | 300 | 1.0% |
| `amenity=cafe` | 300 | 1.0% |
| `amenity=car_rental` | 300 | 1.0% |
| `amenity=car_wash` | 300 | 1.0% |
| `amenity=childcare` | 300 | 1.0% |
| `amenity=clinic` | 300 | 1.0% |
| `amenity=coffee_shop` | 300 | 1.0% |
| `amenity=college` | 300 | 1.0% |
| `amenity=courthouse` | 300 | 1.0% |
| `amenity=dentist` | 300 | 1.0% |
| `amenity=doctors` | 300 | 1.0% |
| `amenity=driving_school` | 300 | 1.0% |
| `amenity=events_venue` | 300 | 1.0% |

![us-tx top-level categories](charts/us-tx_category_top.png)
![us-tx top-15 categories](charts/us-tx_category_top15.png)

### Seasonality

| seasonality | count | % |
|---|---:|---:|
| `permanent` | 30,738 | 98.6% |
| `seasonal` | 433 | 1.4% |
| `unknown` | 19 | 0.1% |

![us-tx seasonality](charts/us-tx_seasonality.png)

### Cities

- Parsed cities for **30,166 / 31,190** rows (96.7%); unique cities = **1313**.

**Top-15 cities by POI count:**

| city | count | % of parsed |
|---|---:|---:|
| `Dallas` | 1,959 | 6.5% |
| `Houston` | 1,680 | 5.6% |
| `Fort Worth` | 971 | 3.2% |
| `Mckinney` | 597 | 2.0% |
| `San Antonio` | 555 | 1.8% |
| `Plano` | 541 | 1.8% |
| `Austin` | 433 | 1.4% |
| `Frisco` | 409 | 1.4% |
| `Irving` | 369 | 1.2% |
| `Amarillo` | 367 | 1.2% |
| `Arlington` | 367 | 1.2% |
| `Denton` | 366 | 1.2% |
| `Tyler` | 347 | 1.2% |
| `Garland` | 318 | 1.1% |
| `Lubbock` | 284 | 0.9% |

![us-tx top cities](charts/us-tx_cities_top15.png)

**Top-10 cities × top-level category (counts):**

| city | aeroway | amenity | barrier | club | craft | emergency | healthcare | highway | historic | landuse | leisure | natural | office | public_transport | railway | shop | tourism | TOTAL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Dallas` | 27 | 773 | 1 | 24 | 15 | 5 | 6 | 0 | 2 | 58 | 202 | 0 | 286 | 66 | 11 | 249 | 234 | 1,959 |
| `Houston` | 23 | 747 | 2 | 8 | 26 | 7 | 9 | 1 | 0 | 7 | 183 | 2 | 231 | 68 | 4 | 275 | 87 | 1,680 |
| `Fort Worth` | 3 | 434 | 0 | 4 | 11 | 4 | 9 | 0 | 0 | 7 | 124 | 1 | 101 | 5 | 8 | 156 | 104 | 971 |
| `Mckinney` | 4 | 198 | 0 | 5 | 2 | 0 | 14 | 0 | 4 | 11 | 87 | 0 | 176 | 0 | 0 | 84 | 12 | 597 |
| `San Antonio` | 6 | 221 | 0 | 5 | 22 | 6 | 0 | 1 | 4 | 0 | 116 | 0 | 16 | 1 | 4 | 61 | 92 | 555 |
| `Plano` | 0 | 180 | 0 | 7 | 2 | 1 | 3 | 0 | 1 | 14 | 90 | 0 | 109 | 9 | 0 | 105 | 20 | 541 |
| `Austin` | 7 | 159 | 1 | 4 | 28 | 2 | 1 | 0 | 0 | 0 | 123 | 2 | 31 | 13 | 4 | 32 | 26 | 433 |
| `Frisco` | 0 | 129 | 0 | 9 | 2 | 0 | 8 | 0 | 1 | 11 | 108 | 0 | 64 | 0 | 0 | 63 | 14 | 409 |
| `Irving` | 0 | 129 | 0 | 4 | 1 | 0 | 4 | 0 | 0 | 27 | 46 | 0 | 59 | 9 | 1 | 67 | 22 | 369 |
| `Amarillo` | 3 | 173 | 0 | 2 | 5 | 1 | 2 | 2 | 0 | 1 | 44 | 0 | 21 | 0 | 0 | 67 | 46 | 367 |


## tw  —  25,049 records

**Missing values per field:** `name`=0, `name_alt`=18,206, `address`=0, `lat`=0, `lon`=0, `category`=0, `seasonality`=0, `original_category`=24,749, `category_top`=0, `city`=2,055

### Numeric distributions (lat, lon)

| field | n | mean | std | min | p25 | median | p75 | max | skew | kurtosis | D'Agostino p | normal @5%? |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `lat` | 25,049 | 24.2257 | 0.8758 | 21.9327 | 23.5833 | 24.5230 | 25.0179 | 25.2830 | -0.741 | -0.755 | 7.68e-149 | no |
| `lon` | 25,049 | 120.9752 | 0.5490 | 118.2868 | 120.5472 | 121.0047 | 121.4962 | 121.9900 | -0.951 | 2.555 | 6.73e-164 | no |

- `lat` is **left-skewed (negative)** (skew=-0.741, kurtosis=-0.755). D'Agostino normality p=7.68e-149 → rejects normality at α=0.05.

- `lon` is **left-skewed (negative)** (skew=-0.951, kurtosis=2.555). D'Agostino normality p=6.73e-164 → rejects normality at α=0.05.

![tw lat hist](charts/tw_lat_hist.png)
![tw lon hist](charts/tw_lon_hist.png)
![tw scatter](charts/tw_scatter.png)

### Categories

- Unique specific categories: **135**, unique top-level categories: **18**

**Top-level category counts (full):**

| category | count | % |
|---|---:|---:|
| `amenity` | 11,091 | 44.3% |
| `shop` | 3,873 | 15.5% |
| `leisure` | 3,275 | 13.1% |
| `tourism` | 2,631 | 10.5% |
| `office` | 2,321 | 9.3% |
| `healthcare` | 300 | 1.2% |
| `landuse` | 300 | 1.2% |
| `railway` | 288 | 1.1% |
| `public_transport` | 265 | 1.1% |
| `club` | 251 | 1.0% |
| `historic` | 128 | 0.5% |
| `craft` | 117 | 0.5% |
| `natural` | 77 | 0.3% |
| `aeroway` | 51 | 0.2% |
| `highway` | 42 | 0.2% |
| `emergency` | 26 | 0.1% |
| `aerialway` | 12 | 0.0% |
| `barrier` | 1 | 0.0% |

**Top-15 specific categories:**

| category | count | % |
|---|---:|---:|
| `amenity=bank` | 300 | 1.2% |
| `amenity=bar` | 300 | 1.2% |
| `amenity=bus_station` | 300 | 1.2% |
| `amenity=cafe` | 300 | 1.2% |
| `amenity=car_rental` | 300 | 1.2% |
| `amenity=car_wash` | 300 | 1.2% |
| `amenity=clinic` | 300 | 1.2% |
| `amenity=coffee_shop` | 300 | 1.2% |
| `amenity=dentist` | 300 | 1.2% |
| `amenity=doctors` | 300 | 1.2% |
| `amenity=fast_food` | 300 | 1.2% |
| `amenity=fire_station` | 300 | 1.2% |
| `amenity=fuel` | 300 | 1.2% |
| `amenity=kindergarten` | 300 | 1.2% |
| `amenity=library` | 300 | 1.2% |

![tw top-level categories](charts/tw_category_top.png)
![tw top-15 categories](charts/tw_category_top15.png)

### Seasonality

| seasonality | count | % |
|---|---:|---:|
| `permanent` | 24,840 | 99.2% |
| `seasonal` | 174 | 0.7% |
| `unknown` | 35 | 0.1% |

![tw seasonality](charts/tw_seasonality.png)

### Cities

- Parsed cities for **22,994 / 25,049** rows (91.8%); unique cities = **1423**.

**Top-15 cities by POI count:**

| city | count | % of parsed |
|---|---:|---:|
| `台北市` | 1,954 | 8.5% |
| `新北市` | 1,867 | 8.1% |
| `台中市` | 1,578 | 6.9% |
| `桃園市` | 1,334 | 5.8% |
| `高雄市` | 1,234 | 5.4% |
| `台南市` | 945 | 4.1% |
| `新竹市` | 628 | 2.7% |
| `竹北市` | 246 | 1.1% |
| `臺北市` | 237 | 1.0% |
| `臺中市` | 232 | 1.0% |
| `嘉義市` | 205 | 0.9% |
| `Taipei` | 201 | 0.9% |
| `台東市` | 199 | 0.9% |
| `屏東市` | 174 | 0.8% |
| `新竹縣` | 159 | 0.7% |

![tw top cities](charts/tw_cities_top15.png)

**Top-10 cities × top-level category (counts):**

| city | aerialway | aeroway | amenity | club | craft | emergency | healthcare | highway | historic | landuse | leisure | natural | office | public_transport | railway | shop | tourism | TOTAL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `台北市` | 3 | 3 | 785 | 41 | 2 | 3 | 59 | 1 | 4 | 64 | 263 | 0 | 275 | 24 | 0 | 237 | 190 | 1,954 |
| `新北市` | 1 | 0 | 789 | 43 | 7 | 1 | 26 | 0 | 3 | 63 | 288 | 8 | 188 | 32 | 14 | 301 | 103 | 1,867 |
| `台中市` | 0 | 1 | 579 | 33 | 19 | 1 | 49 | 0 | 3 | 20 | 250 | 3 | 227 | 8 | 26 | 289 | 70 | 1,578 |
| `桃園市` | 0 | 7 | 570 | 20 | 2 | 0 | 14 | 0 | 1 | 21 | 176 | 4 | 163 | 15 | 6 | 231 | 104 | 1,334 |
| `高雄市` | 0 | 3 | 452 | 22 | 5 | 3 | 30 | 0 | 2 | 7 | 216 | 2 | 183 | 17 | 5 | 246 | 41 | 1,234 |
| `台南市` | 0 | 0 | 355 | 15 | 3 | 1 | 25 | 1 | 1 | 3 | 148 | 5 | 142 | 0 | 11 | 187 | 48 | 945 |
| `新竹市` | 0 | 0 | 284 | 9 | 0 | 0 | 4 | 0 | 6 | 10 | 79 | 1 | 70 | 0 | 9 | 122 | 34 | 628 |
| `竹北市` | 0 | 0 | 84 | 7 | 1 | 1 | 10 | 0 | 0 | 6 | 33 | 0 | 51 | 2 | 4 | 34 | 13 | 246 |
| `臺北市` | 2 | 0 | 116 | 0 | 0 | 0 | 3 | 0 | 0 | 1 | 14 | 0 | 33 | 8 | 0 | 28 | 32 | 237 |
| `臺中市` | 0 | 0 | 146 | 0 | 0 | 0 | 2 | 1 | 1 | 2 | 13 | 0 | 16 | 1 | 2 | 29 | 19 | 232 |
