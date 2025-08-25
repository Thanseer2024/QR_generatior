import qrcode

link = input('Enter the link here : ')
# link = 'https://www.youtube.com/watch?v=dQw4w9WgXcQ' # enter the link here

qr = qrcode.QRCode(version = 1, box_size = 5, border = 5)
qr.add_data(link)
qr.make()

img = qr.make_image(fill_color = 'black', back_color = 'white')
file_name = input('Enter the name of the qr code file: ')
img.save(f'{file_name}.png')
print(f"QR Code saved as {file_name}.png")