class Calculator:
  def __init__(self, a, b):
    self.a = a
    self.b = b
  def add(self):
    c = self.a+self.b
    print(c)
  def sub(self):
    c = self.a - self.b
    print(c)
  def multiply(self):
    c = self.a*self.b
    print(c)
  def div(self):
    c = self.a/self.b
    print(c)
o1 = Calculator(2,2)
o2 = Calculator(3,1)
o3 = Calculator(4,5)
o4 = Calculator(4,2)
o1.add()
o2.sub()
o3.multiply()
o4.div()