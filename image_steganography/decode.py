from PIL import Image


def read_bits(img, count):

    extracted_bits = ""

    for y in range(img.height):
        for x in range(img.width):

            pixel = img.getpixel((x, y))

            for channel in pixel:

                bit = channel & 1
                extracted_bits += str(bit)

                if len(extracted_bits) == count:
                    return extracted_bits

    raise ValueError("Image does not contain enough hidden data")


def bits_to_bytes(bits):

    data = bytearray()

    for i in range(0, len(bits), 8):

        byte_bits = bits[i:i + 8]
        byte_value = int(byte_bits, 2)

        data.append(byte_value)

    return bytes(data)


def extract_msg(img_path):

    img = Image.open(img_path).convert("RGB")

    header_bits = read_bits(img, 32)

    header_bytes = bits_to_bytes(header_bits)

    message_length = int.from_bytes(header_bytes, "big")

    capacity = img.width * img.height * 3

    if message_length * 8 + 32 > capacity:
        raise ValueError("Invalid message length or image is not encoded")

    total_bits = 32 + message_length * 8

    all_bits = read_bits(img, total_bits)

    message_bits = all_bits[32:]

    message_bytes = bits_to_bytes(message_bits)

    return message_bytes.decode("utf-8")


img_path = input("Enter hidden image path: ")

message = extract_msg(img_path)

print("Extracted message:", message)
