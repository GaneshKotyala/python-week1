x = input("File Name :" )
for i in range(len(x)):
    if x[i] == ".":
        p = i
y = ""
for i in range (p+1, len(x)):
    y = y+x[i]

match y:
    case "gif" | "jpg" | "jpeg" | "png":
        print("image/" + y)
    case "txt" | "doc" | "docx" | "pdf":
        print("document/" + y)
    case "mp3" | "wav":
        print("audio/" + y)
    case "mp4" | "mov" | "avi":
        print("video/" + y)
    case _:
        print("application/octet-stream")