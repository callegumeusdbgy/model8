def plus(a, b):
    return a + b

resultat = plus(3, 5)
print(resultat)


def skriv_namn():
    print("Ditt Namn")

skriv_namn()



namn_lista = []

def lagg_till_namn(lista, namn):
    lista.append(namn)

def ta_bort_namn(lista, namn):
    if namn in lista:
        lista.remove(namn)

def andra_namn(lista, gammalt_namn, nytt_namn):
    if gammalt_namn in lista:
        index = lista.index(gammalt_namn)
        lista[index] = nytt_namn


# Test av programmet
lagg_till_namn(namn_lista, "Anna")
lagg_till_namn(namn_lista, "Erik")
andra_namn(namn_lista, "Anna", "Sara")
ta_bort_namn(namn_lista, "Erik")

print(namn_lista)




def rakna(tal1, tal2, operator):
    if operator == "+":
        return tal1 + tal2
    elif operator == "-":
        return tal1 - tal2
    elif operator == "*":
        return tal1 * tal2
    elif operator == "/":
        return tal1 / tal2
    else:
        return "Fel operator"


print(rakna(10, 5, "+"))
print(rakna(10, 5, "-"))
print(rakna(10, 5, "*"))
print(rakna(10, 5, "/"))





def skriv_namn_lista(*namn):
    for i in range(len(namn)):
        print(f"{i + 1}. {namn[i]}")

skriv_namn_lista("Anna", "Erik", "Sara", "Leo")
