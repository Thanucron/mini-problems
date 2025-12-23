# A do Z z ascii

# chr() i o cos, nie pamietam => ord()

# lista = list(range(ord("A"), ord("Z")+1))        # musialbym lambda lub comprehension


lista = []
for i in range(ord("A"), ord("Z")+1):
    lista.append(chr(i))
print(lista)
lista = reversed(lista)         # czm jak od razu printne to jest <list_reverseiterator object at 0x0000024a39f46110>
print(lista)