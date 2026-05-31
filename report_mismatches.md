# Mis-categorized POI report

Detection rule: scan `name` + `name_alt` for any known sub-category keyword (whole-word, case-insensitive). If the longest/leftmost match differs from the assigned `category`, flag the record. Confidence is **high** when both the assigned keyword *and* a competing keyword appear in the name (e.g. "Bank ATM" tagged as `atm`); **medium** when only the competing keyword appears.

- Vocabulary: **127** sub-category values (135 from data + extras ['gate'] − generics ['business', 'car', 'company', 'general_shop', 'park', 'place_of_worship', 'services', 'sport', 'station'])


## us-tx  —  711 flagged of 31,190 (2.3%)

- High-confidence: **121**  •  Medium-confidence: **590**

### Top 20 transitions (current → suggested)

| current | suggested | count |
|---|---|---:|
| `amenity=atm` | `amenity=bank` | 42 |
| `amenity=healthcare` | `amenity=clinic` | 11 |
| `aeroway=terminal` | `unknown=gate` | 10 |
| `amenity=theatre` | `amenity=school` | 10 |
| `amenity=clinic` | `amenity=healthcare` | 9 |
| `tourism=camp_site` | `leisure=resort` | 9 |
| `amenity=car_wash` | `shop=truck` | 8 |
| `amenity=cinema` | `shop=mall` | 7 |
| `leisure=water_park` | `natural=beach` | 7 |
| `shop=car_parts` | `shop=truck` | 7 |
| `shop=mall` | `amenity=marketplace` | 7 |
| `amenity=driving_school` | `shop=truck` | 6 |
| `club=sport` | `leisure=dance` | 6 |
| `healthcare=physiotherapist` | `amenity=hospital` | 6 |
| `leisure=dance` | `amenity=school` | 6 |
| `office=government` | `amenity=courthouse` | 6 |
| `shop=supermarket` | `amenity=marketplace` | 6 |
| `amenity=college` | `amenity=university` | 5 |
| `amenity=theatre` | `amenity=college` | 5 |
| `leisure=amusement_arcade` | `amenity=bar` | 5 |

### Sample records for top 5 transitions


**`amenity=atm` → `amenity=bank`** (42 records). Examples:

- `Amegy Bank ATM`  —  1240 Garth Rd, Baytown, TX 77520  _(matched: bank,atm, conf: high)_
- `American National Bank of Texas - ATM` / alt: "American National Bank of Texas"  —  401 East Highway 243, Canton, TX 75103  _(matched: bank,atm, conf: high)_
- `ATM American State Bank` / alt: "American State Bank"  —  12300 State Highway 64 E, Tyler, TX 75707  _(matched: bank,atm, conf: high)_
- `ATM American State Bank` / alt: "American State Bank"  —  304 N US Highway 69, Huntington, TX 75949  _(matched: bank,atm, conf: high)_
- `ATM American State Bank` / alt: "American State Bank"  —  830 North First St, Timpson, TX 75975  _(matched: bank,atm, conf: high)_

**`amenity=healthcare` → `amenity=clinic`** (11 records). Examples:

- `Bellville Urgent Care Clinic`  —  1412 S Front St, Bellville, TX 77418  _(matched: clinic, conf: medium)_
- `Cypress Family Clinic`  —  8931 Fry Rd, Cypress, TX 77433-6883  _(matched: clinic, conf: medium)_
- `Fast Track Clinic`  —  2600 Lockwood St Ste C, Tahoka, TX 79373  _(matched: clinic, conf: medium)_
- `Onalaska Family Clinic`  —  14181 US Highway 190 W, Onalaska, TX 77360  _(matched: clinic, conf: medium)_
- `Raffa Clinic`  —  Jordan Street 2612, Greenville, TX 75401  _(matched: clinic, conf: medium)_

**`aeroway=terminal` → `unknown=gate`** (10 records). Examples:

- `American Airlines Gate 3`  —  700 Skyway Blvd, Tyler, TX 75704  _(matched: gate, conf: medium)_
- `East Texas Regional Airport - Gate 1` / alt: "East Texas Regional Airport (GGG) East Texas Regional Airport"  —  269 Terminal Cir, Longview, TX 75603  _(matched: gate, conf: medium)_
- `Gate 3 (ABI)` / alt: "Gate 1 (ABI)"  —  Abilene Regional Airport (ABI), Abilene, TX 79602  _(matched: gate, conf: medium)_
- `Gate 4`  —  Tyler, TX 75702  _(matched: gate, conf: medium)_
- `Gate 7`  —  8008 Herb Kelleher Way, Dallas, TX 75235  _(matched: gate, conf: medium)_

**`amenity=theatre` → `amenity=school`** (10 records). Examples:

- `Abilene High School Auditorium`  —  Abilene, TX  _(matched: school, conf: medium)_
- `Clyde High School Naoma Huff Performing Arts Center`  —  Clyde, TX  _(matched: school, conf: medium)_
- `Hebron High School Auditorium`  —    _(matched: school, conf: medium)_
- `Lewisville High School Stuver Auditorium`  —  1098 W Main St, Lewisville, TX 75067-3518  _(matched: school, conf: medium)_
- `Mesquite High School Auditorium`  —  Mesquite, TX  _(matched: school, conf: medium)_

**`amenity=clinic` → `amenity=healthcare`** (9 records). Examples:

- `Anna Family Healthcare`  —  813 W White St Ste 100, Anna, TX 75409  _(matched: healthcare, conf: medium)_
- `Aveanna Healthcare`  —  930 W Centerville Rd, Garland, TX 75041  _(matched: healthcare, conf: medium)_
- `Aveanna Healthcare`  —  915 W Exchange Pkwy, Allen, TX 75013  _(matched: healthcare, conf: medium)_
- `HealthCARE Express Urgent Care`  —  Loop 59 106, Atlanta, TX 75551  _(matched: healthcare, conf: medium)_
- `Innovative Healthcare Dallas`  —  11882 Greenville Ave, Dallas, TX 75243  _(matched: healthcare, conf: medium)_

## tw  —  235 flagged of 25,049 (0.9%)

- High-confidence: **47**  •  Medium-confidence: **188**

### Top 20 transitions (current → suggested)

| current | suggested | count |
|---|---|---:|
| `amenity=atm` | `amenity=bank` | 20 |
| `shop=general_shop` | `shop=mall` | 9 |
| `public_transport=station` | `amenity=school` | 8 |
| `amenity=cafe` | `shop=bakery` | 7 |
| `leisure=sports_hall` | `leisure=stadium` | 7 |
| `amenity=parking` | `amenity=school` | 6 |
| `healthcare=physiotherapist` | `amenity=clinic` | 6 |
| `public_transport=station` | `amenity=university` | 6 |
| `tourism=hostel` | `tourism=guest_house` | 5 |
| `amenity=cultural_centre` | `tourism=museum` | 4 |
| `club=sport` | `amenity=school` | 4 |
| `tourism=guest_house` | `tourism=hostel` | 4 |
| `amenity=arts_centre` | `tourism=gallery` | 3 |
| `amenity=cafe` | `amenity=bar` | 3 |
| `amenity=college` | `amenity=university` | 3 |
| `amenity=nightclub` | `amenity=bar` | 3 |
| `leisure=resort` | `leisure=garden` | 3 |
| `shop=clothes` | `shop=mall` | 3 |
| `tourism=museum` | `amenity=university` | 3 |
| `aerialway=station` | `tourism=zoo` | 2 |

### Sample records for top 5 transitions


**`amenity=atm` → `amenity=bank`** (20 records). Examples:

- `中國信託商業銀行Atm` / alt: "中國信託商業銀行 CTBC Bank Tiong-kok Sìn-thok Siong-gia̍p Gûn-hâng"  —  重慶南路一段86號, 台北市, 100  _(matched: bank, conf: medium)_
- `台新銀行 ATM` / alt: "Taishin International Bank Tâi-sin Kok-chè Siong-gia̍p Gîn-hâng 台新國際商業銀行 Tâi-sin Kok-tsè Siong-gia̍p Gîn-hâng"  —  保安街二段 215, 新北市, 238  _(matched: bank,atm, conf: high)_
- `國泰世華商業銀行-ATM` / alt: "國泰世華商業銀行 Cathay United Bank Kok-thài Sè-hoâ Siong-gia̍p Gîn-hâng Kok-thài Sè-huâ Siong-gia̍p Gîn-hâng"  —  No. 328, Songjiang Road, Zhongshan District, Taipei City 104, Taiwan, R.O.C., 台北市  _(matched: bank,atm, conf: high)_
- `國泰世華商業銀行-ATM` / alt: "國泰世華商業銀行 Cathay United Bank Kok-thài Sè-hoâ Siong-gia̍p Gîn-hâng Kok-thài Sè-huâ Siong-gia̍p Gîn-hâng"  —  No. 60, Section 1, Yuanhuan N. Road, Fengyuan District, Taichung City 420, Taiwan, R.O.C, 台中市  _(matched: bank,atm, conf: high)_
- `國泰世華商業銀行-ATM` / alt: "國泰世華商業銀行 Cathay United Bank Kok-thài Sè-hoâ Siong-gia̍p Gîn-hâng Kok-thài Sè-huâ Siong-gia̍p Gîn-hâng"  —  No. 150, Minzu Rd., East Dist., Hsinchu City 300, Taiwan (R.O.C.), 新竹市  _(matched: bank,atm, conf: high)_

**`shop=general_shop` → `shop=mall`** (9 records). Examples:

- `全國電子` / alt: "E-life Mall Choân-kok Tiān-chú Tsuân-kok Tiān-tsú"  —  中正東路99號, 大園鄉, 桃園縣 337  _(matched: mall, conf: medium)_
- `全國電子` / alt: "E-life Mall Choân-kok Tiān-chú Tsuân-kok Tiān-tsú"  —  新生路284號, 臺東市, 臺東縣 950  _(matched: mall, conf: medium)_
- `全國電子 Digital City` / alt: "全國電子 E-life Mall Choân-kok Tiān-chú Tsuân-kok Tiān-tsú"  —  公園路46號, 屏東市, 900  _(matched: mall, conf: medium)_
- `全國電子 數位家電體驗館-嘉義館門市` / alt: "全國電子 E-life Mall Choân-kok Tiān-chú Tsuân-kok Tiān-tsú"  —  興業西路228號, 嘉義市, 600  _(matched: mall, conf: medium)_
- `全國電子-竹圍門市` / alt: "全國電子 竹圍門市 全國電子 E-life Mall Choân-kok Tiān-chú Tsuân-kok Tiān-tsú"  —  No. 1-1號, Minsheng Rd, 新北市, 251  _(matched: mall, conf: medium)_

**`public_transport=station` → `amenity=school`** (8 records). Examples:

- `MRT Zhongshan Elementary School Station`  —  民權東路1段71號B1, 中山區, 臺北市 104  _(matched: school, conf: medium)_
- `安坑輕軌 (K02) 玫瑰中國城 站` / alt: "玫瑰中國城 Rose China Town moiˇ gui zungˊ guedˋ sangˇ Mûi-kùi Tiong-kok-siâⁿ Muî-kuì Tiong-kok-siânn 玫瑰中国城 Méiguī Zhōngguóchéng 輕軌玫瑰中國城站 LRT Xinhe Elementary School Sta. ㄑㄧㄥㄍㄨㄟˇㄇㄟˊㄍㄨㄟㄓㄨㄥㄍㄨㄛˊㄔㄥˊㄓㄢˋ 轻轨玫瑰中国城站 qīngguǐméiguīzhōngguóchéngzhàn 安坑輕軌 Ankeng Light Rail 安坑軽軌 Àm-khiⁿ Khin-thih 暗坑輕鐵 Àm-khinn Khin-thih Đường sắt nhẹ An Khanh"  —  新店區, 23156  _(matched: school, conf: medium)_
- `安坑輕軌 (K08) 新和國小站` / alt: "新和國小 Xinhe Elementary School xinˊ foˇ guedˋ seuˋ Sin-hô Kok-sió 新和国小 Xīnhé guóxiǎo"  —  新店區, 新北市 231  _(matched: school, conf: medium)_
- `捷運三民高中站 MRT Sanmin Senior High School Station` / alt: "三民高中 Sanmin Senior High School 三民高中 Sanmin Senior High School samˊ minˇ goˊ zungˊ Sam-bîn-ko-tiong Sam-bîn Ko-tiong sān mín gāo zhōng"  —  蘆洲區三民路105號B1, 蘆洲市, 新北市 247  _(matched: school, conf: medium)_
- `捷運前鎮高中站Cianjhen Senior High School Station` / alt: "捷運前鎮高中站(五甲) (R5) 前鎮高中 Cianjhen Senior High School qienˇ ziinˋ goˊ zungˊ Chiân-tìn Ko-tiong Tsiân-tìn Ko-tiong 前镇高中 qián zhèn gāo zhōng"  —  高雄市前鎮區中山四路、鎮中路口, 高雄市, 高雄市 806  _(matched: school, conf: medium)_

**`amenity=cafe` → `shop=bakery`** (7 records). Examples:

- `85°C Bakery Cafe`  —  中山路一段373號, 花壇鄉, 503  _(matched: bakery,cafe, conf: high)_
- `85度C` / alt: "85°C Bakery Cafe"  —    _(matched: bakery,cafe, conf: high)_
- `85度C` / alt: "85°C Bakery Cafe"  —  嘉義縣水上鄉中山路2段402號  _(matched: bakery,cafe, conf: high)_
- `85度C` / alt: "85°C Bakery Cafe"  —  金門縣金城鎮民族路252號  _(matched: bakery,cafe, conf: high)_
- `85度C Daily Cafe` / alt: "85度C 85°C Bakery Cafe 85C ベーカリーカフェ"  —  苗栗縣通霄鎮中山路223號  _(matched: bakery,cafe, conf: high)_

**`leisure=sports_hall` → `leisure=stadium`** (7 records). Examples:

- `國立臺北教育大學體育館 Ntue Stadium`  —  和平東路二段134號, 大安區, 台北 106  _(matched: stadium, conf: medium)_
- `屏東縣立體育場 Pingtung Stadium`  —  台灣900屏東縣屏東市溝美里勝利路9號, 屏東市, 900  _(matched: stadium, conf: medium)_
- `新竹市立體育館` / alt: "新竹市體育館 Hsinchu Municipal Stadium 新竹市立スタジアム 新竹市立體育場"  —  東區公園路295號；No. 295 Gongyuan Road, East District, Hsinchu City, 300  _(matched: stadium, conf: medium)_
- `板樹體育館` / alt: "Banshu Sports Center ㄅㄢˇㄕㄨˋㄊㄧˇㄩˋㄍㄨㄢˇ 板树体育馆 bǎnshùtǐyùguǎn Banshu stadium"  —  溪城路 90, 新北市, 220  _(matched: stadium, conf: medium)_
- `清華大學新體育館 NTHU Stadium`  —    _(matched: stadium, conf: medium)_