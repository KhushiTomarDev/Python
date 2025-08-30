#Write a program to fill in a letter template given below with name and date
#letter = '''
# Dear <|Name|>,
# You are selected!
# <|Date|>
# '''

name=input("Enter your name : ")
date=input("Enter the date : ") 

print( f'''
 Dear {name},
 You are selected!
 {date}
 ''')

letter = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''
print(letter.replace("<|Name|>", "Khushi").replace('<|Date|>', '24 September'))