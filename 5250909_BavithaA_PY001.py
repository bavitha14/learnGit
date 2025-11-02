I have made changes 

def calculate_factorial(num):
    if num <= 0:
        return "Invalid Input"
    final_digit = num % 10
    result = 1
    for j in range(1, final_digit + 1):
        result *= j
    return result

def find_smallest_digit(num):
    if num <= 0:
        return "Invalid Input"
    min_digit = 9
    while num > 0:
        current = num % 10
        if current < min_digit:
            min_digit = current
        num //= 10
    return min_digit


def reverse_number(num):
    if num <= 0:
        return "Invalid Input"
    flipped = 0
    while num > 0:
        current = num % 10
        flipped = flipped * 10 + current
        num //= 10
    return flipped


if __name__ == "__main__":
    car_speed = 145
    transmission_ratio = 213
    motor_rpm = 3000  
    
    print("Factorial of last digit:", calculate_factorial(car_speed))
    print("Smallest digit:", find_smallest_digit(car_speed))
    print("Reversed  ratio:", reverse_number(transmission_ratio))
    print("Reversed number (Invalid test):", reverse_number(-5))