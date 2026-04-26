import os

from flask import Flask, abort, redirect, render_template, request, url_for

from db import (
    create_post,
    delete_post,
    get_post,
    get_posts,
    get_posts_count,
    init_db as db_init_db,
    update_post,
)

app = Flask(__name__)
app.config["DB_PATH"] = os.getenv("DB_PATH", "board.db")


@app.route("/")
def home():
    return redirect(url_for("posts_list"))


@app.route("/posts")
def posts_list():
    per_page = 10
    page = request.args.get("page", default=1, type=int)
    q = request.args.get("q", "").strip()
    sort = request.args.get("sort", "latest").strip()
    allowed_sorts = {"latest", "oldest", "title"}
    if sort not in allowed_sorts:
        sort = "latest"
    if page is None or page < 1:
        page = 1

    total_posts = get_posts_count(q=q, db_path=app.config.get("DB_PATH"))
    total_pages = (total_posts + per_page - 1) // per_page
    if total_pages == 0:
        total_pages = 1
    if page > total_pages:
        page = total_pages

    posts = get_posts(page=page, per_page=per_page, q=q, sort=sort, db_path=app.config.get("DB_PATH"))
    return render_template(
        "posts/list.html",
        posts=posts,
        page=page,
        total_pages=total_pages,
        has_prev=page > 1,
        has_next=page < total_pages,
        q=q,
        sort=sort,
    )


@app.route("/posts/new")
def post_new():
    return render_template(
        "posts/new.html",
        error_message=None,
        form_action=None,
        post=None,
    )


@app.route("/posts", methods=["POST"])
def post_create():
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()

    if not title or not content:
        return (
            render_template(
                "posts/new.html",
                error_message="제목과 내용을 모두 입력해 주세요.",
                form_action=None,
                post={"title": title, "content": content},
            ),
            400,
        )

    post_id = create_post(title, content, app.config.get("DB_PATH"))
    return redirect(url_for("post_detail", post_id=post_id))


@app.route("/posts/<int:post_id>")
def post_detail(post_id):
    post = get_post(post_id, app.config.get("DB_PATH"))
    if post is None:
        abort(404)
    return render_template("posts/detail.html", post=post)


@app.route("/posts/<int:post_id>/edit")
def post_edit(post_id):
    post = get_post(post_id, app.config.get("DB_PATH"))
    if post is None:
        abort(404)
    return render_template(
        "posts/new.html",
        error_message=None,
        form_action=url_for("post_update", post_id=post_id),
        post=post,
    )


@app.route("/posts/<int:post_id>/edit", methods=["POST"])
def post_update(post_id):
    post = get_post(post_id, app.config.get("DB_PATH"))
    if post is None:
        abort(404)

    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()

    if not title or not content:
        return (
            render_template(
                "posts/new.html",
                error_message="제목과 내용을 모두 입력해 주세요.",
                form_action=url_for("post_update", post_id=post_id),
                post={"title": title, "content": content},
            ),
            400,
        )

    update_post(post_id, title, content, app.config.get("DB_PATH"))
    return redirect(url_for("post_detail", post_id=post_id))


@app.route("/posts/<int:post_id>/delete", methods=["POST"])
def post_delete(post_id):
    post = get_post(post_id, app.config.get("DB_PATH"))
    if post is None:
        abort(404)

    delete_post(post_id, app.config.get("DB_PATH"))
    return redirect(url_for("posts_list"))


def init_db(db_path=None):
    db_init_db(db_path or app.config.get("DB_PATH"))


init_db()


if __name__ == "__main__":
    app.run(debug=True)
