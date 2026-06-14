unsorted_ls= [77,34,55,45,9,13,22,35,99]
sorted_ls=[unsorted_ls[0]]

for ele in unsorted_ls [1:]:
    i=len(sorted_ls)-1
    sorted_ls.append(ele)
    while i!=0 and sorted_ls[i-1]>sorted_ls[i]:
        sorted_ls[i-1], sorted_ls[i]=sorted_ls[i], sorted_ls[i-1]
        i-=1

print(sorted_ls)