"""ดึงข้อมูลจริงของแพร่ แล้วเขียนลง data.json (GitHub Actions รันให้ทุก 30 นาที)"""
import json
import ssl
import sys
import time
import urllib.request
from pathlib import Path

OUT = Path(__file__).with_name("data.json")
STATION = "69t"  # Air4Thai: อุตุนิยมวิทยาจังหวัดแพร่
AIR4THAI = "https://air4thai.pcd.go.th/services/getNewAQI_JSON.php"
WEATHER = ("https://api.open-meteo.com/v1/forecast?latitude=18.14&longitude=100.14"
           "&current=temperature_2m,relative_humidity_2m&timezone=Asia%2FBangkok")

# Air4Thai ส่งใบรับรอง SSL มาไม่ครบชุด จึงเติมใบตัวกลางของ Let's Encrypt (YR1-YR3 หมดอายุ ก.ย. 2028)
SSL = ssl.create_default_context()
SSL.verify_flags |= ssl.VERIFY_X509_PARTIAL_CHAIN
SSL.load_verify_locations(Path(__file__).with_name("letsencrypt.pem"))


def fetch(url):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30, context=SSL) as r:
                return json.load(r)
        except OSError:
            if attempt == 2:
                raise
            time.sleep(5)


def air():
    last = next(s for s in fetch(AIR4THAI)["stations"] if s["stationID"] == STATION)["AQILast"]
    value = float(last["PM25"]["value"])
    if value < 0:
        raise ValueError("station has no PM2.5 reading")
    return {"pm25": value, "pm25_time": f"{last['date']}T{last['time']}"}


def weather():
    cur = fetch(WEATHER)["current"]
    return {"temp": cur["temperature_2m"], "humidity": cur["relative_humidity_2m"], "weather_time": cur["time"]}


def main():
    data = {"pm25": None, "pm25_time": None, "temp": None, "humidity": None, "weather_time": None}
    if OUT.exists():  # แหล่งไหนล่ม ให้คงค่าเดิมพร้อมเวลาเดิมไว้ นาฬิกาจะตัดค่าที่เก่าเกิน 3 ชม. เอง
        data.update(json.loads(OUT.read_text(encoding="utf-8")))
    failed = 0
    for source in (air, weather):
        try:
            data.update(source())
        except Exception as e:
            failed += 1
            print(f"::warning::{source.__name__} failed: {e}")
    OUT.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(data))
    if failed == 2:
        sys.exit("all sources failed")


if __name__ == "__main__":
    main()
