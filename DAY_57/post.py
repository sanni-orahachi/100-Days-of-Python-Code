import requests


class Post:
    def __init__(self):
        self.blog_url = "https://api.npoint.io/acfee19aee6b480249de"
        self.blog_response = requests.get(url=self.blog_url)
        self.blogs = self.blog_response.json()

    def fetch_post(self, blog_num):
        for blog in self.blogs:
            identity = blog["id"]
            if identity == blog_num:
                blog_data = blog
                return blog_data
