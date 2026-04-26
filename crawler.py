import argparse

import requests
from bs4 import BeautifulSoup

RSS_SOURCES = {
    "google": "https://news.google.com/rss?hl=ko&gl=KR&ceid=KR:ko",
    "yna": "https://www.yonhapnewstv.co.kr/browse/feed/",
}
MAX_ITEMS = 10


def clean_text(text: str) -> str:
    return " ".join((text or "").split())


def extract_summary(description_html: str) -> str:
    if not description_html:
        return "요약 없음"

    soup = BeautifulSoup(description_html, "html.parser")

    for br in soup.find_all("br"):
        br.replace_with("\n")

    text = clean_text(soup.get_text(separator=" "))
    return text if text else "요약 없음"


def fetch_news(url: str, limit: int = 10):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    feed_soup = BeautifulSoup(response.content, "xml")
    items = feed_soup.find_all("item")[:limit]

    news_list = []
    for item in items:
        title = clean_text(item.title.get_text()) if item.title else "제목 없음"
        link = clean_text(item.link.get_text()) if item.link else "링크 없음"
        pub_date = clean_text(item.pubDate.get_text()) if item.pubDate else "시간 정보 없음"

        raw_description = item.description.get_text() if item.description else ""
        summary = extract_summary(raw_description)

        news_list.append(
            {
                "title": title,
                "summary": summary,
                "link": link,
                "pub_date": pub_date,
            }
        )

    return news_list


def print_news(news_items):
    print("=" * 80)
    print(f"뉴스 RSS 크롤링 결과 (총 {len(news_items)}건)")
    print("=" * 80)

    for idx, news in enumerate(news_items, start=1):
        print(f"[{idx}] {news['title']}")
        print(f"발행시간: {news['pub_date']}")
        print(f"요약    : {news['summary']}")
        print(f"링크    : {news['link']}")
        print("-" * 80)


def parse_args():
    parser = argparse.ArgumentParser(description="뉴스 RSS 크롤러")
    parser.add_argument(
        "--source",
        choices=["google", "yna"],
        default="yna",
        help="RSS 소스 선택 (google 또는 yna)",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    rss_url = RSS_SOURCES[args.source]

    try:
        news_items = fetch_news(rss_url, MAX_ITEMS)
        if not news_items:
            print("가져온 뉴스가 없습니다.")
            return
        print_news(news_items)
    except requests.RequestException as e:
        print(f"RSS 요청 중 오류가 발생했습니다: {e}")
    except Exception as e:
        print(f"예상치 못한 오류가 발생했습니다: {e}")


if __name__ == "__main__":
    main()
