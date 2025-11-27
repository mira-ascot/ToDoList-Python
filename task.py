class Task:
    next_id=1
    def __init__(self,title,done=False):
        self.id=Task.next_id
        Task.increment_next_id()
        self.title=title
        self.done=done
    
    @classmethod
    def increment_next_id(cls):
        cls.next_id+=1
    
    @classmethod
    def decrement_next_id(cls):
        cls.next_id-=1
    
    def mark_as_done(self):
        self.done=True

    def __str__(self):
        return f"{self.id}. {self.title} [{"✅" if self.done else "❌"}]"
