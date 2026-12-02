class CircularQueue(): #only put something in the bracket if it is a subclass inheriting from a superclass
  def __init__(self,maxItems):
    self.item = [None]*maxItems
    self.front = 0
    self.rear = -1
    self.size = 0
    self.maxSize = maxItems
  def isFull(self):
    return self.size == self.maxSize
    
  def isEmpty(self):
    return self.size = 0
    
  def enQueue(self, item):
    if self.size == self.maxSize:
      print("Queue is full")
  else:
    self.rear = (self.rear+1)%(self.maxSize)
    self.size += 1
    self.item[self.rear] = item

  def deQueue(self):
    if self.size == 0:
      return "Queue Empty"
    else:
      first = self.item[self.front]
      self.size -= 1
      self.front = (self.front+1)%(self.maxSize)
      return first

 def show(self):
   return self.item[self.front:self.rear+1] #Add one because otherwise the slice will end before the rear. Use : because that is how you slice a list.
  


    
