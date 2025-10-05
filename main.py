def mean(a, array_size): 
    sum = 0 
    for i in range(0, array_size): 
        sum = sum + a[i] 
    return sum / array_size 

def median(a,array_size): 
    a.sort() 
    if array_size % 2 !=0: 
        return a[array_size // 2] 
    return (a[(array_size - 1) // 2] + a[array_size // 2]) / 2 


number_of_elements = int(input("Enter number of elements: "))
elements = [] 
for i in range(0, number_of_elements): 
    element = int(input(f"Enter element{i + 1}: ")) 
    elements.append(element)   

print("The array is:", elements)

print("Mean =", mean(elements, number_of_elements)) 
print("Median =", median(elements, number_of_elements))
