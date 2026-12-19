
# Unit 1 - Q1.1
# Prime, Armstrong, Palindrome, GCD and LCM

while True:
    print("\n1. Prime Number")
    print("2. Armstrong Number")
    print("3. Palindrome Number")
    print("4. GCD and LCM")
    print("5. Number Pattern")
    print("0. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 0:
        print("Program Ended")
        break

    elif choice == 1:
        n = int(input("Enter a number: "))
        count = 0

        for i in range(1, n + 1):
            if n % i == 0:
                count += 1

        if n > 1 and count == 2:
            print("Prime Number")
        else:
            print("Not Prime Number")

    elif choice == 2:
        n = int(input("Enter a number: "))
        temp = n
        total = 0
        power = len(str(n))

        while temp > 0:
            digit = temp % 10
            total += digit ** power
            temp //= 10

        if total == n and n >= 0:
            print("Armstrong Number")
        else:
            print("Not Armstrong Number")

    elif choice == 3:
        n = input("Enter a number: ")

        if n == n[::-1]:
            print("Palindrome Number")
        else:
            print("Not Palindrome")

    elif choice == 4:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = a, b

        while b != 0:
            a, b = b, a % b

        gcd = abs(a)
        lcm = 0 if x == 0 or y == 0 else abs(x * y) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 5:
        rows = int(input("Enter rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    else:
        print("Invalid Choice")
        continue
