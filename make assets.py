from PIL import Image, ImageDraw

def create_image(name, color, text):
    img = Image.new("RGBA", (300, 300), color)
    draw = ImageDraw.Draw(img)
    draw.text((110, 140), text, fill="white")
    img.save(f"assets/{name}.png")

create_image("dog_normal", "#3498db", "🙂")
create_image("dog_study", "#2ecc71", "📖")
create_image("dog_blink", "#9b59b6", "👀")
create_image("dog_happy", "#f1c40f", "🎉")

print("Assets created!")