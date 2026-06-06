file = input("File name: ").strip().lower()
ext = file.split(".")[-1]
if "." in file:
    ext = file.split(".")[-1]
else:
    ext = ""
match ext:
    case "gif":
        print("image/gif")
    case "jpg" | "jpeg":
        print("image/jpeg")
    case "png":
        print("image/png")
    case "pdf":
        print("application/pdf")
    case "txt":
        print("text/plain")
    case "zip":
        print("application/zip")
    case _:
        print("application/octet-stream")
