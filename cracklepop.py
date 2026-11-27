

def prime_number(x: int)-> bool:
    if x < 2:
        return False

    for i in range(2, int(x**0.5) +1):
        if x % i == 0:
            return False

    return True


def prime_factors(x: int)-> list[int]:
    factors: list[int] = []

    if prime_number(x):
        factors.append(x)

        return factors

    i = 2
    while x > 1:
        if x % i == 0:
            factors.append(i)
            x = (x/i)

        else:
            i +=1

    return factors

def list_contains(list: list[int], x:int) -> bool:
    return x in list


def main():
    i = 2
    print(1)
    while i <= 100:
        factors = prime_factors(i)
        if list_contains(factors, 3) and list_contains(factors, 5):
            print("CracklePop")
        elif list_contains(factors, 3) and not list_contains(factors, 5):
            print("Crackle")
        elif not list_contains(factors, 3) and  list_contains(factors, 5):
            print("Pop")
        elif not list_contains(factors, 3) and  not list_contains(factors, 5):
            print(i)
        i += 1

if __name__ == "__main__":
    main()
    


