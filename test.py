from Turtles.primef import *

def test_rsa():
    p, q, n, e, c, d = rsa("Hello World!")

    m = rsa_dec(c, d, n)

    print(f'{m = }')

def test_Schmidt_Samoa():
    p, q, n, c, d = Schmidt_Samoa("Hello World!")

    m = Schmidt_Samoa_dec(c, d, p, q)

    print(f'{m = }')

def main():
    # test_rsa()
    test_Schmidt_Samoa()

    exit()

if __name__ == "__main__":
    main()