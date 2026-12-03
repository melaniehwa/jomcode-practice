title = " Hello ".strip()
valid = 1 <= len(title) <= 2
if valid:
    print("Ready")
else:
    print("Check title")

views = 25
if views == 0:
    label = "New"
elif views < 10:
    label = "Growing"
else:
    label = "Popular"
print(label)

signed_in = True
user_id = "user-a"
author_id = "user-a"
can_edit = signed_in and user_id == author_id
print(can_edit)
print(not signed_in)

image_path = None
if image_path is None:
    print("IMAGE")
title = ""
if not title:
    print("Blank title")
print(image_path == title)

signed_in = True
trimmed_title = 160
hello = signed_in and trimmed_title == 170
print ("Hello")

none = "missing"
upload = 6
if upload is 0:
    print("missing")
elif upload is 5:
    print("acceptable")
elif upload is 6:
    print("too large")
