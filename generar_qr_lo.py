import qrcode
from PIL import Image, ImageDraw, ImageFont

# 1. Configuración básica
data = "https://saulfisio.github.io/Recovery/"
texto_frase = "CONOCE NUESTROS SERVICIOS"

# 2. Generar QR
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=2)
qr.add_data(data)
img_qr = qr.make_image(fill_color="black", back_color="white").convert('RGB')
w, h = img_qr.size

# 3. Insertar Logo (Opcional, si existe)
try:
    logo = Image.open("img/Recurso 4.png")
    logo.thumbnail((w//4, h//4), Image.LANCZOS)
    img_qr.paste(logo, ((w - logo.size[0])//2, (h - logo.size[1])//2))
except:
    print("Logo no encontrado, continuando sin él.")

# 4. Añadir lienzo para el texto
espacio_texto = 50
final_img = Image.new('RGB', (w, h + espacio_texto), 'white')
final_img.paste(img_qr, (0, 0))

# 5. Escribir texto centrado
draw = ImageDraw.Draw(final_img)
try:
    font = ImageFont.truetype("arial.ttf", 22)
except:
    font = ImageFont.load_default()

# Calcular centro
bbox = draw.textbbox((0, 0), texto_frase, font=font)
txt_w = bbox[2] - bbox[0]
draw.text(((w - txt_w)//2, h + 5), texto_frase, fill="black", font=font)

# 6. Guardar
final_img.save("qr_recovery_final.png")
print("¡Listo! Archivo: qr_recovery_final.png")