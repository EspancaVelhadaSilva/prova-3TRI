carros = ["Camaro SS", "Mustang GT", "Lamborghini Gallardo", "Ferrari LaFerrari", "BMW M3 GTR"]
print("Lista inicial:", carros)

carros.append("Mercedez")
print("Depois de adicionar no final:", carros)


carros.insert(4, "Subaru Impreza")
print("Depois de adicionar no meio:", carros)

carros.remove("Mustang GT")
print("Lista final:", carros)