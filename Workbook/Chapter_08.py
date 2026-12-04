from pathlib import Path
path = Path("posts") / "draft.json"
print(path.name)
print(path.suffix)

class Post:
    def __init__(self, title: str):
        self.title = title.strip()

    def preview(self) -> str:
        return self.title[:9]

post = Post(" Hello world ")
print(post.preview())

def image_label(path: str | None) -> str:
    return "No image" if path is None else path

print(image_label(None))
print(image_label("a/photo.png"))

import json
def main():
    print(json.dumps({"ok": True}))

if __name__ == "__main__":
    main()

class A:
 def __init__(self, title: str):
        self.title = title.strip()

def preview(self) -> str:
        return self.title[:9]

post = Post(" Hi ")
print(post.preview())

class Counter:
    def __init__(self, a, b):
        self.count = 0

    def increment(self):
        self.count += 1

post = Post (" Hello world ")
print(post.preview())   
