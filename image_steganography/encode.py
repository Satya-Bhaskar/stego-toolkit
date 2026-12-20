from PIL import Image
def hide_bit(pixl, sec_bit):
    return (pixl & 254) | sec_bit
def msg_to_bin(msg_bytes):
    
    bin_msg = ""
    for c in msg_bytes:
        bin_msg += format(c, "08b")
    return bin_msg
def hide(source, dest, msg):
    img = Image.open(source).convert("RGB")
    msg_bytes = msg.encode("UTF-8")
    header = len(msg_bytes).to_bytes(4, "big")
    data = header + msg_bytes
    width, height = img.size
    index = 0
    capacity = width * height * 3
    bin_msg = msg_to_bin(data) 
    if len(bin_msg) > capacity:
        raise ValueError("Message is too large for this image")

    
    for y in range(height):
        if index >= len(bin_msg):
            break
        for x in range(width):
            if index >= len(bin_msg):
                break
            pixel = img.getpixel((x,y))
            r,g,b = pixel
            pixel_values = [r,g,b]
            for i in range(3):
                if index >= len(bin_msg):
                    break
                pixel_values[i] = hide_bit(pixel_values[i], int(bin_msg[index]))
                index += 1
            img.putpixel((x,y), tuple(pixel_values))
        
    img.save(dest)
    print("image saved successfully!!")
    print(f"output : {dest}")
source = input("enter source image path : ")
output = input("enter dest image path : ")
msg = input("enter msg to be hidden : ")
hide(source, output, msg)
