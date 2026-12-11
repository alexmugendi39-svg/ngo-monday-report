NGO Nutrition Program - Automated Weekly Report
What it does
Every Monday at 07:00, this script reads fresh nutrition data, generates 3 charts, and produces a self-contained HTML report the director can open, print, or forward.

Output
reports/report_YYYY-MM-DD.html - e.g. report_2026-12-14.html
Contains: current date in title, 1-paragraph summary, 3 embedded charts (no extra files needed).

Install
pip install pandas matplotlib schedule
Run / Test
python generate_nutrition_report.py
# Run twice and check you get 2 files if you change the date, or run once and confirm report loads in browser.
# To test scheduling without waiting for Monday, temporarily change .monday.at("07:00") to .every(1).minutes
Schedule
Windows: Task Scheduler -> run python generate_nutrition_report.py every Monday 07:00
Mac/Linux: cron 0 7 * * 1 python /path/to/generate_nutrition_report.py
Or keep the built-in schedule loop running.
Data format - data/nutrition_latest.csv
county,children_screened,malnourished_cases,meals_served,month

Pricing Note - Monthly Retainer
For an automated report like this: KES 25,000 - 40,000 per month retainer.
Covers: weekly automated report, data cleaning, 2 revisions per month, email/WhatsApp delivery support.
Setup fee (one-time): KES 15,000 for building the script + testing.

