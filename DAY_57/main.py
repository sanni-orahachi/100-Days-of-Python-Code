from flask import Flask, render_template
from post import Post


app = Flask(__name__)


@app.route('/')
def home():
    class_value = Post()
    return render_template("index.html", posts=class_value.blogs)


@app.route('/post/<int:blog_id>')
def get_post(blog_id):
    class_value = Post()
    blog = class_value.fetch_post(blog_num=blog_id)
    return render_template("post.html", blog_post=blog)


if __name__ == "__main__":
    app.run(debug=True)
