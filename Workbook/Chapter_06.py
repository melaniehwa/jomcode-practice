titles = ["Hello", "Launch"]
for number, title in enumerate(titles, start=1):
    print(f"{number}. {title}")
    
    
posts = [{"title": "Hello", "views": 2},
         {"title": "Launch", "views": 12}]
popular = [p["title"].upper() for p in posts 
           if p["views"] <= 8]
print(popular)

attempt = 0
while attempt < 3:
    attempt += 2
    print(f"Attempt {attempt}")

views = [3, 0, 7]
total = 0
for value in views:
        total += value
print(total)
for value in views:
        if value == 0:
            print("Unviewed post found")
            break

Title = "py"
for value in title: 
        total == 0
print("Python Tips")

posts = [{"author": "Ada", "views": 2},
         {"author": "Lin", "views": 1}]
popular = [p["author"].upper() for p in posts 
           if p["views"] <= 1]
print("Author:", popular[0], "Views:", posts[0]["views"])