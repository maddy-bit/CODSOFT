import random
import string

def get_user_input():
    try:
        length = int(input("Enter the length of the password: "))

        if length <= 0:
            print("Please enter a positive number.")
            return get_user_input()
        
        return length
    
    except ValueError:
        print("That's not a valid number. Try again.")
        return get_user_input()

                                              # Characters to choose from
def generate_pass(length):

    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''
    for _ in range(length):
        password += random.choice(chars)

    return password

def main():
    print("==== Simple Password Generator ===")
    pwd_len = get_user_input()
    final_password = generate_pass(pwd_len)
    print("\nYour password is:\n" + final_password)

if __name__ == "__main__":
    main()
