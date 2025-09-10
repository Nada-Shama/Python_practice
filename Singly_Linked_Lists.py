      
class SLNode:
    def __init__(self, value):
        self.value=value
        self.next = None

class Slist:
    def __init__(self):
        self.head= None
        
    def add_to_front(self,value):
        new_node= Slist(value)
        current_head = self.head
        new_node.next = current_head
        self.head = new_node
        
    def print_values(self):
        runner= self.head
        while(runner!= None):
           print(runner.value) 
        runner= runner.next
        return self
    
    def add_to_back(self,val):
        if self.head == None:  
            self.add_to_front(val)
            return self
        new_node = SLNode(val)
        runner = self.head
        while (runner.next != None):
            runner = runner.next
        runner.next = new_node
        return self
  