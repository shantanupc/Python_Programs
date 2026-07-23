import time

def SumEven(No):
    Sum = 0

    for i in range(2,No,2):
        Sum = Sum + i

    print("Summation of even: ",Sum)

def SumOdd(No):
    Sum = 0

    for i in range(1,No,2):
        Sum = Sum + i

    print("Summation of odd: ",Sum)


def main():
    start_time1 = time.perf_counter()

    SumEven(100000000)
    
    end_time1 = time.perf_counter()

    start_time = time.perf_counter()

    SumOdd(1000000000)

    end_time = time.perf_counter()

    print(f"Time required is: {end_time1 - start_time1:.4f}")
    print(f"Time required is: {end_time - start_time:.4f}")


if __name__ == "__main__":
    main()