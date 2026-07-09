#Algorithm

def fizz_buzz(number):
    results: list[str] = []

    for index in range(1, number + 1):
        if index % 3 == 0 and index % 5 == 0:
            results.append("FizzBuzz")
        elif index % 3 == 0:
            results.append("Fizz")
        elif index % 5 == 0:
            results.append("Buzz")
        else:
            results.append(str(index))
    
    return results


n = 30
print(fizz_buzz(n))