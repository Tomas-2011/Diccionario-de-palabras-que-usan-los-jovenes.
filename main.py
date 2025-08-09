while True:
    meme_dict = {"CRINGE": "Algo excepcionalmente raro o embarazoso","LOL": "Una respuesta común a algo gracioso", "RANDOM": "Algo aleatorio o inesperado", "STALKEAR": "Vigilar el perfil de alguien en redes sociales", "CREEPY": "aterrador, siniestro o perturbador"}
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("No se encontro esa palabra")
