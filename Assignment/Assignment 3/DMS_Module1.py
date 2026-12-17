
import DMS

def main():
    user_input = input("Enter data : ")

    print("Data Type:", DMS.data_type(user_input))
    print("Memory Address:", DMS.memory_address(user_input))
    print("Size (bytes):", DMS.size_of(user_input))

if __name__ == "__main__":
    main()