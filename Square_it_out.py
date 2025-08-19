def sq_filter(start,end):
    nums=list(range(start,end+1))        
    squares=[]
    even=[]
    odd=[]
    for n in nums:
        sq=n*n
        squares.append(sq)
        if sq%2==0:
            even.append(sq)
        else:
            odd.append(sq)
    print("Squares=",squares)
    print("Even Squares=",even)
    print("Odd Squares=",odd)
start=int(input("Enter the starting number: "))
end=int(input("Enter the ending number: "))
sq_filter(start,end)