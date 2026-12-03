data = ["1John", "1Bob", "3Helen", "2Linda", "1Lennie", "3Jack"]
name = data[0]
num = ""
for char in name:
  if char.isdigit():
    num += char
  else:
    break
name = name[len(num):]
return int(num), name
class PriorityQueue():
  def __init__(self):
    self.items

  def parse(self,entry):
    digits = ""
    for char in entry:
      if char isdigit():
        digits += char
      else:
        break
    if not digits:
        raise ValueError (f"Entry {entry} is not valid")
    name = entry[len(digits):]
    return int(digits), name

  def is_empty(self):
  return len(self.items) == 0
    
  def dequeue(self):
    if self.is_empty():
      raise IndexError("cant pop from an empty list")
    return self.items.pop(0)[1]

  def enqueue(self, entry):
    priority,name = self.parse(entry)
    index = len(self.items)
    for i, (p,_) in enumerate(self.items):
      if p > priority:
        index = i
        break
    self.items.insert(index, (priority,name))
    

