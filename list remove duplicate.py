def remove_duplicates_loop(input_list):
    output_list = []
    for item in input_list:
        if item not in output_list:
            output_list.append(item)
    return output_list

def remove_duplicates_set(input_list):
    return list(set(input_list))
a= [1,1,1,2,3,4,4,6,7,8,7,5,5,5,3,3]    
print(a)
c= remove_duplicates_loop(a)
d= remove_duplicates_set(a)
print (c,d)