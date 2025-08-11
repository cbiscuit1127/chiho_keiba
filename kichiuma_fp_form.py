from pprint import pformat, pprint
import requests
from bs4 import BeautifulSoup
import urllib.parse
import datetime as dt
import logging

from kichiuma_models import Horse, Race

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")


def main(date=dt.date.today(), no=11, id_=20, p="fp"):
    url = f"https://www.kichiuma-chiho.net/php/search.php"
    payload = {
        "race_id": f"{date.strftime('%Y%m%d')}{no:02d}{id_:02d}",
        "date": urllib.parse.quote(f"{date.year}/{date.month}/{date.day}"),
        "no": no,
        "id": id_,
        "p": p,
    }
    logging.info(f"PAYLOAD: {pformat(payload)}")

    r = requests.get(url, params=payload)
    logging.info(f"URL    : {r.url}")
    r.raise_for_status()
    r.encoding = r.apparent_encoding
    soup = BeautifulSoup(r.text, "lxml")

    # テーブルを取得
    fp_form = soup.select_one("#fp_form").find("table")
    race = Race()
    for row in fp_form.find_all("tr"):
        cells = row.find_all("td")
        if len(cells) == 0:
            continue
        horse = Horse(
            wakuban=cells[0].text.strip(),
            umaban=cells[1].text.strip(),
            hyouka=cells[2].text.strip(),
            sp_nouryokuchi=cells[3].text.strip(),
            name=cells[4].text.strip(),
            senkouryoku=cells[5].text.strip(),
            sp_shinrai=cells[7].text.strip(),
            sp_chousei=cells[9].text.strip(),
            sp_saidai=cells[11].text.strip(),
            sueashiryoku=cells[13].text.strip(),
        )
        race.horses.append(horse)
        print(horse)


if __name__ == "__main__":
    main(no=9)
