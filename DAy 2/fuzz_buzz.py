def fizz_buzzz(input):
    try:
        input = int(input)

        if (input % 3 == 0) and (input % 5 == 0):
            return "FizzBuzz"
        elif input % 3 == 0:
            return "Fizz"
        elif input % 5 == 0:
            return "Buzz"
        else: 
            return input
    except ValueError:
        print("Enter a number")
# Test Rum
answer = fizz_buzzz(15)
print(answer)
answer = fizz_buzzz(6)
print(answer)
answer = fizz_buzzz(10)
print(answer)
answer = fizz_buzzz(17)
print(answer)
answer = fizz_buzzz("hsbf")
print(answer)
