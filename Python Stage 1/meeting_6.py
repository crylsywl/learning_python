def calculate_average():
    scores = [70, 85, 90, 65, 80]  
    total = 0  

    for score in scores:
        total += score  
   
    average = total / len(scores) 
   
    if average >= 70:
        status = "Pass"
    else:
        status = "Fail"
    print("Average score: ", average)
    print("Pass status: ", status)

print("Exam Score Average Calculator")
calculate_average()

def find_even_numbers():
    number_list = []
    count = int(input("Enter the number of values in the list: "))

    for i in range(count):
        value = int(input("Enter value : "))
        number_list.append(value)
    even_numbers = []
    for number in number_list:
        if number % 2 == 0:
            even_numbers.append(number)
    return even_numbers

result = find_even_numbers()
print("Even numbers in the list:", result)