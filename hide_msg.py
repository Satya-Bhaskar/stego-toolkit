from PIL import Image
def hide_bit(pixl, sec_bit):
    return (pixl & 254) | sec_bit
def msg_to_bin(msg):
    msg_byts = msg.encode("UTF-8")
    bin_msg = ""
    for c in msg_byts:
        bin_msg += format(c, "08b")
    bin_msg += "00000000"
    return bin_msg
def hide(source, dest, msg):
    img = Image.open(source).convert("RGB")
    width, height = img.size
    index = 0
    bin_msg = msg_to_bin(msg) 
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
source = "visual_challenge.png"
output = "msg_hidden.png"
msg = input("enter msg to be hidden : ")
hide(source, output, msg)
