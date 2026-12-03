file = open("document.bin", "wb")
text = "This is good"
data = text.encode("ascii")
file.write(data)
file.close()