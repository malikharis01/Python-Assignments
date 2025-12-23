list1 = [1,2,[32,54,[3,4],5],6]
sum = 0

for i in list1:
    if isinstance(i,list):
        for j in i:
            if isinstance(j,list):
                for k in j:
                        sum += k
            else:
                 sum += j
    else:
         sum += i
print(sum)

   



  


   


        

    


   


