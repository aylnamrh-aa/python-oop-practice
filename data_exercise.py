#16
numbers = [4, 8, 15, 16, 23, 42]
even = []
odd = []
big_numbers = []

for i in numbers:
    if i%2==0:
        even.append(i)

    else:
        odd.append(i)
    if i>20:
            big_numbers.append(i)
print(even)
print(odd)
print(big_numbers)







#18

stock = {
    "GPS": 10,
    "Sensor": 5,
    "Camera": 3
}

sales = {
    "GPS": 4,
    "Sensor": 2,
    "Camera": 5
}
remaining_stock={}

for i in stock:
     remaining_stock[i]=stock[i]-sales[i]
     if sales[i]>stock[i]:
          remaining_stock[i]=0
     

print(remaining_stock)


#19

names = ["Ali", "Nigar", "Murad", "Leyla"]
scores = [85, 92, 67, 74]
dict={}

for i in range (len(names)):
     dict[names[i]]=scores[i]

print(dict)


#20

clients = [
    {"name": "Araz", "balance": 0},
    {"name": "Bravo", "balance": -200},
    {"name": "Kontakt", "balance": 350},
    {"name": "Optimal", "balance": -50}
]
for i in clients:
     if i["balance"]<0:
          i["status"]="in debt"
     elif i["balance"]>0:
          i["status"]="overpaid"
     else:
          i["status"]="balanced"
print(clients)


#21
number = 2468
hasil=1
while number>0:
    hasil= hasil* (number%10)
    number= number//10
print(hasil)



#22
files = [
    "report.xlsx",
    "contract.docx",
    "photo.png",
    "invoice.pdf",
    "table.xlsx",
    "scan.pdf"
]
excel_files = []
word_files = []
pdf_files = []
other_files = []

for i in files:
     if i[i.index("."):]==".pdf":
          pdf_files.append(i)
     elif i[i.index("."):]==".xlsx":
          excel_files.append(i)
     elif i[i.index("."):]==".docx":
          word_files.append(i)
     else:
          other_files.append(i)

print(excel_files)
print(word_files)
print(pdf_files)
print(other_files)


#23
results = [
    ("Ali", 75),
    ("Nigar", 96),
    ("Murad", 88),
    ("Leyla", 96)
]
students=[]
the_highest_score=0

for i in results:
     if i[1]>the_highest_score:
          the_highest_score=i[1]
for i in results:
     if i[1]==the_highest_score:
          students.append(i[0])

print(students)
print(the_highest_score)


#24
registered = {"Ali", "Nigar", "Murad", "Leyla", "Samir"}
attended = {"Ali", "Leyla", "Samir", "Tural"}
registered=list(registered)
attended=list(attended)

Registered_attended= []
Registered_absent= []
Unregistered_attended= []

for i in registered:
     if i in attended:
          Registered_attended.append(i)
     else:
          Registered_absent.append(i)
for i in attended:
     if i not in registered:
          Unregistered_attended.append(i)

Registered_attended=set(Registered_attended)
Registered_absent=set(Registered_absent)
Unregistered_attended=set(Unregistered_attended)
print(Registered_attended)
print(Registered_absent)
print(Unregistered_attended)


#25
orders = [
    {"id": "ORD-001", "customer": "Araz", "amount": 250, "status": "paid"},
    {"id": "ORD-002", "customer": "Bravo", "amount": 500, "status": "unpaid"},
    {"id": "ORD-003", "customer": "Kontakt", "amount": 150, "status": "paid"},
    {"id": "ORD-004", "customer": "Optimal", "amount": 0, "status": "cancelled"},
    {"id": "ORD-005", "customer": "Irshad", "amount": 700, "status": "paid"}
]
paid_orders = []
unpaid_orders = []
cancelled_orders = []
paid_total = 0
largest_paid_customer = ""
max_paid=0

for i in orders:
     if i["status"]=="paid":
          paid_orders.append(i["customer"])
     elif i["status"]=="unpaid":
          unpaid_orders.append(i["customer"])
     else:
          cancelled_orders.append(i["customer"])

     paid_total+=i["amount"]
     if i["amount"]>max_paid:
          max_paid=i["amount"]
          largest_paid_customer=i["customer"]

print(paid_orders)
print(unpaid_orders)
print(cancelled_orders)
print(paid_total)
print(largest_paid_customer)


