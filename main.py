import time
from functools import wraps

def timing_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Function {func.__name__} took {end_time - start_time} seconds to execute")
        return result
    return wrapper

@timing_decorator
def example_function1():
    time.sleep(1)
    print("Example function 1 executed")

@timing_decorator
def example_function2():
    time.sleep(2)
    print("Example function 2 executed")

@timing_decorator
def example_function3():
    time.sleep(3)
    print("Example function 3 executed")

def main():
    example_function1()
    example_function2()
    example_function3()

    @timing_decorator
    def example_function4(n):
        time.sleep(n)
        print(f"Example function 4 executed with sleep {n} seconds")

    example_function4(4)

    class ExampleClass:
        @timing_decorator
        def example_method(self):
            time.sleep(1)
            print("Example method executed")

    example_class = ExampleClass()
    example_class.example_method()

    def example_function5(n):
        time.sleep(n)
        print(f"Example function 5 executed with sleep {n} seconds")

    decorated_function5 = timing_decorator(example_function5)
    decorated_function5(5)

    @timing_decorator
    def example_function6(n):
        time.sleep(n)
        print(f"Example function 6 executed with sleep {n} seconds")

    example_function6(6)

if __name__ == "__main__":
    main()