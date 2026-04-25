from flask import Flask, abort, redirect, render_template, request, url_for

from db import create_post, get_post, get_posts, init_db as db_init_db

app = Flask(__name__)


@app.route("/")
def home():
    return redirect(url_for("posts_list"))


@app.route("/posts")
def posts_list():
    posts = get_posts(app.config.get("DB_PATH"))
    return render_template("posts/list.html", posts=posts)


@app.route("/posts/new")
def post_new():
    return render_template("posts/new.html", error_message=None)


@app.route("/posts", methods=["POST"])
def post_create():
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()

    if not title or not content:
        return (
            render_template(
                "posts/new.html",
                error_message="제목과 내용을 모두 입력해 주세요.",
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


def init_db(db_path=None):
    db_init_db(db_path or app.config.get("DB_PATH"))


init_db()


if __name__ == "__main__":
    app.run(debug=True)
