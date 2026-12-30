# Weekly Florida fishing reports

`reports.json` feeds the "What's being caught" section. Only `reports.json` changes each week.

Regions: ne Northeast, sc Space Coast, ce Central lakes, ok Lake Okeechobee, se Southeast, ke Keys, sw Southwest, tb Tampa Bay, nc Nature Coast and Big Bend, ph Panhandle.

Each item: `region`, `modes` (beach, pier, inshore, offshore, lake), `fish` (names as used in index.html), optional `from`, `date` (when the fish were reported caught), `text`, `source`, `url`.

Rules
- Use only reports whose own page shows a date in the last 14 days. A page title saying "December 2026" is not a report date. If the date is unclear, leave it out.
- Write the text fresh in one to three short sentences: fish, bait, general area. No copied wording, names of customers, phone numbers or exact private spots.
- Skip marketing pages, forecasts written as if they were catches, AI-written daily reports, and charter pages that repeat the same list every week.
- Do not use ReelCaster catch reports. Its terms do not allow it.
- No report for a region is fine. Never invent one.
- Two or three items per region at most. Prefer sources that name a bait.
- Run `python3 tools/check_reports.py` and publish only if it says OK.

Sources that have worked
- Tampa Bay Beacons weekly columns (tampabaybeacons.com): Tampa Bay, and Pasco and North Pinellas
- The Daily Sun "Waterline: Fishing report" (Charlotte Harbor, Venice, Sarasota)
- Navarre Newspaper pier reports (navarrenewspaper.com)
- Great Days Outdoors Northwest Florida Fishing Report (greatdaysoutdoors.com)
- Juno Bait weekly report (junobait.com), Palm Beach County
- FishingBooker report pages, under fishingbooker.com/reports/destination/us/ : FL, flagler-county, space-coast, emerald-coast, FL/clewiston, tampa-bay, southwest-florida, florida-keys
- Beach Gazette (beachgazette.org), Jacksonville Beaches
