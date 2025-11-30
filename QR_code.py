import qrcode

img = qrcode.make("https://www.youtube.com/@CodeWithHarry")

img.save("CodeWithHarry.png") # type: ignore
