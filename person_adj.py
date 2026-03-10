import random

class Person():
    def __init__(self, firstname, lastname):
        self.first_name = firstname
        self.last_name = lastname
        self.id = random.randint(1000,9999)
        self.num_friends = 0
    def full_name(self):
        return_str = (f"{self.first_name} {self.last_name}")
        return return_str
    def __str__(self):
        return_str = (f"{self.full_name()} ({self.id})")
        return return_str
    def update_friends(self):
        self.num_friends += 1

def build_adj(data):
    adj_dict = dict()
    for node in data:
        a = node[0]
        b = node[1]
        if a in adj_dict:
            adj_dict[a].append(b)
        else:
            adj_dict[a] = [b]
        if b in adj_dict:
            adj_dict[b].append(a)
        else:
            adj_dict[b] = [a]
        a.update_friends()
        b.update_friends()
    return adj_dict   

def display_adj(adj_dict):
    for key, val in adj_dict.items():
        print(f"{key.id}: {key.full_name()}, number of friends: {key.num_friends} ")
        for i in val:
            print(f"  {i}")

if __name__ == '__main__':
    p1 = Person("Anita", "Racinez")
    p2 = Person("Clem", "Jameson")
    p3 = Person("Lars", "Eriksson")
    p4 = Person("Jed", "Jones")
    data = [(p1, p2), (p2, p3), (p1, p4), (p2, p4)]
    display_adj(build_adj(data))
