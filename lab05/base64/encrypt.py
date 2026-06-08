import base64

def main ():
    print("--- CHUONG TRINH BAT DAU ---")
    input_srting = input ("Nhap thong tin can ma hoa:")
    
    encoded_bytes = base64.b64encode(input_srting.encode("utf-8"))
    encode_string = encoded_bytes.decode("utf-8")
    
    with open ("data.txt", "w") as file:
        file.write(encode_string)
        
        print ("Thong tin da duoc ma hoa va luu vao file data.txt")
if __name__ == "__main__":
        main()