# class fruit:
#     def __init__(self,color1,size,taste,preference):
#         self.color = color1
#         self.size = size    
#         self.taste = taste
#         self.preference = preference
#     def display(self):
#         print(self.color,self.size,self.taste,self.preference)
#     def changetaste(self):
#         a = input("what dous it taste like ??")
#         self.taste = a
#     def lespreference(self):
#         self.preference -= 1 
#     def incpref(self):
#         self.preference += 1 
    
#opperations u can do with stack = push pop   peek stack last in first out 

class Stackthing:
    def __init__(self,size):
        self.list =[]
        self.length = size
    def push(self,item):
        if len(self.list) < 5:
            self.list.append(item)
        else: 
            print("sorry the stack is full i cant add more ")
    def pop(self):
        if len(self.list) > 0:
            self.list.pop()
        else:
            print("nhu u there is nothing left to pop")
    def peek(self):
        if len(self.list) > 0:
            print(self.list[-1])
        else:
            print("sorry there is nothing here ")
    def checksize(self):
        print("the size of your stack is",len(self.list))
    def display(self):
        if len(self.list) > 0:
            print(self.list)
        else:
            print("sorry there is nothing here ")
        
opened = ["[","(","{"]
closed = ["]",")","}"]


checker = Stackthing(105)
text = "(a+q+4g)+(f+d-e)"


for i in text:
    print(i)
    if i in opened:
        checker.push(i)














































# stack.push(4)
# stack.push(39)
# stack.push(21)
# stack.push(8)
# stack.push(12)
# stack.push(45)
# stack.push("hello")

# print("stacked")


# stack.display()

# stack.peek()

# stack.pop()

# stack.peek()
# stack.pop()
# stack.pop()
# stack.pop()
# stack.pop()
# stack.pop()



# stack.display()

# stack.peek()


