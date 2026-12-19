from PIL import Image
def extract_msg(img_path):
    img = Image.open(img_path).convert("RGB")
    extracted_bits = ""
    
    for y in range(img.height):
        for x in range(img.width):
            pixel = img.getpixel((x,y))

            for channel in pixel:
                bit = channel & 1
                extracted_bits += str(bit)
                if len(extracted_bits) == 8 :
                    byte_value = int(extracted_bits, 2)
                    if byte_value == 0 :
                        return extracted_message.decode("UTF-8")
                    extracted_message.append(byte_value)
                    extracted_bits = ""
    raise ValueError("no end marker is found in this image")
extracted_message = bytearray()
hidden_msg = extract_msg("msg_hidden.png")
print(f"extracted image : {hidden_msg} ")

    