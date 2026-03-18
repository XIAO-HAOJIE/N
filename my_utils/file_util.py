def print_file_info(fil_name):
    try:
        with open(fil_name,"r",encoding="UTF-8") as file:
            print(file.read())
    except FileNotFoundError as e:
        print(e)

def append_to_file(file_name,data):
    with open(file_name,"a",encoding="UTF-8") as file:
            file.write(data)
            file.flush()

if __name__ == '__main__':
    print_file_info("test.txt")
    append_to_file("test.txt","hello")
