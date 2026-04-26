import argparse
import os

from crawler import MAX_ITEMS, RSS_SOURCES, fetch_news
from db import get_connection, init_db


def parse_args():
    parser = argparse.ArgumentParser(description="RSS 뉴스 시드 스크립트")
    parser.add_argument(
        "--source",
        choices=list(RSS_SOURCES.keys()),
        default="google",
        help="RSS 소스 선택",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=MAX_ITEMS,
        help="가져올 뉴스 개수",
    )
    parser.add_argument(
        "--db-path",
        default=os.getenv("DB_PATH", "board.db"),
        help="SQLite DB 경로",
    )
    return parser.parse_args()


def build_content(news):
    summary = (news.get("summary") or "요약 없음").strip()
    link = (news.get("link") or "링크 없음").strip()
    pub_date = (news.get("pub_date") or "시간 정보 없음").strip()
    return f"{summary}\n\n링크: {link}\n발행시간: {pub_date}"


def seed_posts(source: str, limit: int, db_path: str) -> int:
    rss_url = RSS_SOURCES[source]
    news_items = fetch_news(rss_url, limit)

    init_db(db_path)

    inserted_count = 0
    with get_connection(db_path) as conn:
        for news in news_items:
            title = (news.get("title") or "").strip()
            if not title:
                continue

            exists = conn.execute(
                "SELECT 1 FROM posts WHERE title = ? LIMIT 1",
                (title,),
            ).fetchone()
            if exists:
                continue

            content = build_content(news)
            conn.execute(
                "INSERT INTO posts (title, content) VALUES (?, ?)",
                (title, content),
            )
            inserted_count += 1

        conn.commit()

    return inserted_count


def main():
    args = parse_args()
    inserted_count = seed_posts(args.source, args.limit, args.db_path)
    print(f"{inserted_count}건 추가됨")


if __name__ == "__main__":
    main()
