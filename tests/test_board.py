from pathlib import Path
import tempfile

import pytest


@pytest.fixture()
def client():
    temp_dir = tempfile.TemporaryDirectory()
    db_path = str(Path(temp_dir.name) / "test_board.db")

    import app as app_module

    app_module.app.config["TESTING"] = True
    app_module.app.config["DB_PATH"] = db_path
    app_module.init_db(db_path)

    with app_module.app.test_client() as c:
        yield c

    temp_dir.cleanup()


def test_root_redirects_to_posts(client):
    response = client.get("/")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/posts")


def test_posts_list_page_renders(client):
    response = client.get("/posts")
    assert response.status_code == 200
    assert "The Reading List" in response.get_data(as_text=True)


def test_new_post_page_renders(client):
    response = client.get("/posts/new")
    assert response.status_code == 200
    assert "제목을 입력하세요" in response.get_data(as_text=True)


def test_create_post_and_view_detail(client):
    create_response = client.post(
        "/posts",
        data={"title": "첫 글", "content": "첫 번째 내용"},
        follow_redirects=False,
    )

    assert create_response.status_code == 302
    location = create_response.headers["Location"]
    assert "/posts/" in location

    detail_response = client.get(location)
    detail_html = detail_response.get_data(as_text=True)
    assert detail_response.status_code == 200
    assert "첫 글" in detail_html
    assert "첫 번째 내용" in detail_html

    list_response = client.get("/posts")
    list_html = list_response.get_data(as_text=True)
    assert "첫 글" in list_html


def test_create_post_rejects_blank_fields(client):
    response = client.post(
        "/posts",
        data={"title": "   ", "content": ""},
        follow_redirects=False,
    )

    assert response.status_code == 400
    assert "제목과 내용을 모두 입력" in response.get_data(as_text=True)


def test_missing_post_returns_404(client):
    response = client.get("/posts/999999")
    assert response.status_code == 404


def test_detail_page_has_edit_and_delete_controls(client):
    create_response = client.post(
        "/posts",
        data={"title": "수정삭제 글", "content": "내용"},
        follow_redirects=False,
    )
    post_url = create_response.headers["Location"]

    detail_response = client.get(post_url)
    html = detail_response.get_data(as_text=True)

    assert "수정" in html
    assert "삭제" in html
    assert "정말 삭제할까요?" in html


def test_edit_page_reuses_new_form_and_prefills_values(client):
    create_response = client.post(
        "/posts",
        data={"title": "원래 제목", "content": "원래 내용"},
        follow_redirects=False,
    )
    post_id = create_response.headers["Location"].rstrip("/").split("/")[-1]

    edit_response = client.get(f"/posts/{post_id}/edit")
    html = edit_response.get_data(as_text=True)

    assert edit_response.status_code == 200
    assert "제목을 입력하세요" in html
    assert "원래 제목" in html
    assert "원래 내용" in html


def test_update_post_changes_data_and_redirects_to_detail(client):
    create_response = client.post(
        "/posts",
        data={"title": "수정 전", "content": "수정 전 내용"},
        follow_redirects=False,
    )
    post_id = create_response.headers["Location"].rstrip("/").split("/")[-1]

    update_response = client.post(
        f"/posts/{post_id}/edit",
        data={"title": "수정 후", "content": "수정 후 내용"},
        follow_redirects=False,
    )

    assert update_response.status_code == 302
    assert update_response.headers["Location"].endswith(f"/posts/{post_id}")

    detail_response = client.get(f"/posts/{post_id}")
    html = detail_response.get_data(as_text=True)
    assert "수정 후" in html
    assert "수정 후 내용" in html
    assert "수정 전" not in html


def test_delete_post_removes_item_and_redirects_to_list(client):
    create_response = client.post(
        "/posts",
        data={"title": "삭제될 글", "content": "삭제될 내용"},
        follow_redirects=False,
    )
    post_id = create_response.headers["Location"].rstrip("/").split("/")[-1]

    delete_response = client.post(f"/posts/{post_id}/delete", follow_redirects=False)

    assert delete_response.status_code == 302
    assert delete_response.headers["Location"].endswith("/posts")

    missing_response = client.get(f"/posts/{post_id}")
    assert missing_response.status_code == 404
