# 🚖 Uber Ride Booking & Business Performance Dashboard | Power BI + Web

Analysis of **150,000 Uber bookings in Delhi NCR (Jan to Dec 2025)**: booking performance, revenue, vehicle mix, cancellations, peak hours and payments. Delivered as a Power BI report, a responsive web dashboard (`web/index.html`) and a reproducible Python analysis.

# http://localhost:8000/web/index.html

![Dashboard](docs/dashboard.png)

## 📁 Repository structure
| Path | Contents |
|---|---|
| `powerbi/power_bi_uber.pbix` | Power BI report |
| `data/uber.xlsx` | Source data (`Sheet1` bookings, `Veh_IMG`, `Sheet3` icon lookups) |
| `web/index.html` | Standalone interactive dashboard (light/dark theme, mobile friendly). Open in a browser |
| `data/market_sources.csv` | Sourced market figures for Uber, Rapido, Ola, Porter |
| `analysis/analyze.py` | Recomputes every KPI to `insights.json` |
| `docs/DAX_measures.md` | DAX measures used for the KPIs |
| `video/` | Project walkthrough video |

## 📊 KPIs
| KPI | Value |
|---|---|
| Total bookings | 150,000 |
| Successful bookings | 93,000 (62.0%) |
| Cancelled by driver | 27,000 (18.0%) |
| Cancelled by customer | 10,500 (7.0%) |
| No driver found | 10,500 (7.0%) |
| Incomplete rides | 9,000 (6.0%) |
| Booking revenue (completed) | ₹47.26 M |
| Average booking value | ₹508 |
| Average distance | 26 km |
| Avg customer / driver rating | 4.40 / 4.23 |

## 🌐 India ride-hailing market (public data)
The dashboard's top section compares **Uber, Rapido and Ola** using published figures (`data/market_sources.csv`, with source for every number): monthly users, share of all rides, bike/3-wheeler and four-wheeler share, FY24 vs FY25 revenue and losses, and Porter for trucks/logistics.

Notes: shares are media/analyst estimates (not audited) and sources differ; ranges are plotted at the midpoint or floor; no truck-booking share for ride apps was found, so Truck appears only through Porter's revenue. The Uber analysis below is real booking-level data from `uber.xlsx`.

## 🔍 Key insights
1. **Driver cancellations are the biggest leak**: 18% of bookings, about 2.6x customer cancellations.
2. **About ₹28.9 M of potential revenue is not realised**: only 62% of bookings complete. Each +1 point of success rate is worth roughly ₹0.76 M.
3. **Two daily demand peaks**: around 10:00 and a stronger one at 18:00; night hours (00:00 to 04:00) are about 1/9 of peak.
4. **Auto is the top vehicle by revenue** (₹11.7 M, 25%), followed by Go Mini and Go Sedan. Average value (~₹508) and success rate (~62%) are almost identical across vehicles.
5. **UPI is the most used payment method** (45% of completed rides), cash 25%.
6. **Demand is flat across weekdays and months**; January is highest, February lowest (shorter month).

### Recommendations
- Introduce driver cancellation penalties and acceptance incentives, especially at 9 to 11 and 16 to 20.
- Pre-position drivers for the evening peak to cut "No Driver Found".
- Show accurate pickup pins and ETA to reduce "Wrong Address" and "Driver not moving" customer cancellations.
- Promote UPI/wallet offers to reduce cash handling.

## ▶️ Run
```bash
pip install -r requirements.txt
cd analysis && python analyze.py      # regenerates insights.json
open web/index.html                   # dashboard
```
Open `powerbi/power_bi_uber.pbix` in Power BI Desktop; the data source path may need re-pointing to `data/uber.xlsx`.

## 🧰 Tech
Power BI, DAX, Python (pandas), HTML/CSS/JS, Chart.js.


⭐ If you find this project useful, feel free to star the repository and share feedback.
