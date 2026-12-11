# NGO Nutrition Program - Automated Weekly Report
# Runs every Monday at 07:00, saves report_YYYY-MM-DD.html
import pandas as pd
import matplotlib.pyplot as plt
import datetime, os, base64, logging, schedule, time

logging.basicConfig(filename="report.log", level=logging.INFO, format="%(asctime)s | %(message)s")

def generate_report():
    df = pd.read_csv("data/nutrition_latest.csv")
    # Analysis
    total_children = int(df["children_screened"].sum())
    total_mal = int(df["malnourished_cases"].sum())
    total_meals = int(df["meals_served"].sum())
    mal_rate = round(total_mal / total_children * 100, 1)
    top_county = df.loc[df["malnourished_cases"].idxmax(), "county"]
    os.makedirs("charts", exist_ok=True)

    # CHART 1: Children screened by county
    c1 = df.sort_values("children_screened", ascending=False)
    plt.figure(figsize=(8,4.2))
    plt.bar(c1["county"], c1["children_screened"], color="#1F4E79")
    plt.title("Children Screened by County")
    plt.ylabel("Children"); plt.xticks(rotation=25); plt.tight_layout()
    plt.savefig("charts/chart1_screened.png", dpi=150); plt.close()

    # CHART 2: Malnourished cases by county
    c2 = df.sort_values("malnourished_cases", ascending=False)
    plt.figure(figsize=(8,4.2))
    plt.bar(c2["county"], c2["malnourished_cases"], color="#C0392B")
    plt.title("Malnourished Cases by County")
    plt.ylabel("Cases"); plt.xticks(rotation=25); plt.tight_layout()
    plt.savefig("charts/chart2_malnourished.png", dpi=150); plt.close()

    # CHART 3: Meals served by county
    c3 = df.sort_values("meals_served", ascending=False)
    plt.figure(figsize=(8,4.2))
    plt.bar(c3["county"], c3["meals_served"], color="#2E7D32")
    plt.title("Meals Served by County")
    plt.ylabel("Meals"); plt.xticks(rotation=25); plt.tight_layout()
    plt.savefig("charts/chart3_meals.png", dpi=150); plt.close()

    return {"total_children": total_children, "total_mal": total_mal, "total_meals": total_meals, "mal_rate": mal_rate, "top_county": top_county}

def img_to_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def build_html_report(data, timestamp, date_str):
    img1 = img_to_base64("charts/chart1_screened.png")
    img2 = img_to_base64("charts/chart2_malnourished.png")
    img3 = img_to_base64("charts/chart3_meals.png")
    summary = f"In this reporting period, the program screened {data['total_children']:,} children across {7} counties, identified {data['total_mal']:,} malnourished cases ({data['mal_rate']}% malnutrition rate), and served {data['total_meals']:,} meals. {data['top_county']} recorded the highest number of malnourished cases and requires prioritized follow-up and additional nutrition support in the coming week."
    html = f"""<html><head><meta charset='utf-8'><title>Nutrition Report {date_str}</title></head>
    <body style="font-family:Arial; max-width:750px; margin:30px auto; color:#222">
    <div style="border-top:6px solid #1F4E79; padding-top:10px">
    <p style="color:#666; margin:0">NGO NUTRITION PROGRAM - WEEKLY REPORT</p>
    <h2>Nutrition Program Report: {timestamp}</h2>
    <p style="color:#666">Fresh data from data/nutrition_latest.csv</p></div>
    <div style="display:flex; gap:12px">
    <div style="flex:1; background:#F2F6FA; padding:15px; border-radius:8px"><p>Children Screened</p><h3>{data['total_children']:,}</h3></div>
    <div style="flex:1; background:#FCECEA; padding:15px; border-radius:8px"><p>Malnourished Cases</p><h3>{data['total_mal']:,} ({data['mal_rate']}%)</h3></div>
    <div style="flex:1; background:#EAF5EA; padding:15px; border-radius:8px"><p>Meals Served</p><h3>{data['total_meals']:,}</h3></div>
    <div style="flex:1; background:#FFF8E1; padding:15px; border-radius:8px"><p>Highest Need</p><h3>{data['top_county']}</h3></div></div>
    <h3>Summary</h3><p style="line-height:1.6">{summary}</p>
    <h3>1. Children Screened by County</h3><img src="data:image/png;base64,{img1}" width="680" style="max-width:100%">
    <h3>2. Malnourished Cases by County</h3><img src="data:image/png;base64,{img2}" width="680" style="max-width:100%">
    <h3>3. Meals Served by County</h3><img src="data:image/png;base64,{img3}" width="680" style="max-width:100%">
    <p style="color:#888; font-size:13px; margin-top:20px">Generated automatically every Monday at 07:00. No manual editing.</p>
    </body></html>"""
    os.makedirs("reports", exist_ok=True)
    filename = f"reports/report_{date_str}.html"
    with open(filename, "w") as f: f.write(html)
    print(f"Report saved to {filename}")
    return filename

def weekly_job():
    try:
        now = datetime.datetime.now()
        timestamp = now.strftime("%A %d %B %Y at %H:%M")
        date_str = now.strftime("%Y-%m-%d")
        data = generate_report()
        build_html_report(data, timestamp, date_str)
        logging.info("Weekly report generated OK")
    except Exception as e:
        logging.error(f"Report failed: {e}")
        print(f"Failed: {e}")

if __name__ == "__main__":
    weekly_job()
    schedule.every().monday.at("07:00").do(weekly_job)
    print("Scheduler started... waiting for Monday 07:00")
    while True:
        schedule.run_pending()
        time.sleep(60)
