def uniqueElement(elements):
    new_list=[]
    for i in elements:
        if i not in new_list:
            new_list.append(i)
    return new_list
    
print(uniqueElement([1,2,3,4,3,4,1]))

        