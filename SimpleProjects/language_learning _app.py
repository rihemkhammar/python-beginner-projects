import random
words = [
    {"spanish": "hola", "french": "bonjour"},
    {"spanish": "adiós", "french": "au revoir"},
    {"spanish": "por favor", "french": "s'il vous plaît"},
    {"spanish": "gracias", "french": "merci"},
    {"spanish": "lo siento", "french": "désolé"},
    {"spanish": "sí", "french": "oui"},
    {"spanish": "no", "french": "non"},
    {"spanish": "buenos días", "french": "bonjour"},
    {"spanish": "buenas tardes", "french": "bon après-midi"},
    {"spanish": "buenas noches", "french": "bonne nuit"},
    {"spanish": "amigo", "french": "ami"},
    {"spanish": "familia", "french": "famille"},
    {"spanish": "amor", "french": "amour"},
    {"spanish": "casa", "french": "maison"},
    {"spanish": "escuela", "french": "école"},
    {"spanish": "trabajo", "french": "travail"},
    {"spanish": "agua", "french": "eau"},
    {"spanish": "comida", "french": "nourriture"},
    {"spanish": "pan", "french": "pain"},
    {"spanish": "leche", "french": "lait"},
    {"spanish": "coche", "french": "voiture"},
    {"spanish": "tren", "french": "train"},
    {"spanish": "avión", "french": "avion"},
    {"spanish": "ciudad", "french": "ville"},
    {"spanish": "país", "french": "pays"},
    {"spanish": "tiempo", "french": "temps"},
    {"spanish": "día", "french": "jour"},
    {"spanish": "noche", "french": "nuit"},
    {"spanish": "hombre", "french": "homme"},
    {"spanish": "mujer", "french": "femme"},
    {"spanish": "niño", "french": "garçon"},
    {"spanish": "niña", "french": "fille"},
    {"spanish": "perro", "french": "chien"},
    {"spanish": "gato", "french": "chat"},
    {"spanish": "cielo", "french": "ciel"},
    {"spanish": "sol", "french": "soleil"},
    {"spanish": "luna", "french": "lune"},
    {"spanish": "estrella", "french": "étoile"},
    {"spanish": "mar", "french": "mer"},
    {"spanish": "montaña", "french": "montagne"},
    {"spanish": "río", "french": "rivière"},
    {"spanish": "árbol", "french": "arbre"},
    {"spanish": "flor", "french": "fleur"},
    {"spanish": "verde", "french": "vert"},
    {"spanish": "rojo", "french": "rouge"},
    {"spanish": "azul", "french": "bleu"},
    {"spanish": "blanco", "french": "blanc"},
    {"spanish": "negro", "french": "noir"},
    {"spanish": "grande", "french": "grand"},
    {"spanish": "pequeño", "french": "petit"},
    {"spanish": "nuevo", "french": "nouveau"},
    {"spanish": "viejo", "french": "vieux"},
    {"spanish": "bueno", "french": "bon"},
    {"spanish": "malo", "french": "mauvais"},
    {"spanish": "feliz", "french": "heureux"},
    {"spanish": "triste", "french": "triste"},
    {"spanish": "rápido", "french": "rapide"},
    {"spanish": "lento", "french": "lent"},
    {"spanish": "fácil", "french": "facile"},
    {"spanish": "difícil", "french": "difficile"},
    {"spanish": "dinero", "french": "argent"},
    {"spanish": "tienda", "french": "magasin"},
    {"spanish": "mercado", "french": "marché"},
    {"spanish": "libro", "french": "livre"},
    {"spanish": "escribir", "french": "écrire"},
    {"spanish": "leer", "french": "lire"},
    {"spanish": "hablar", "french": "parler"},
    {"spanish": "escuchar", "french": "écouter"},
    {"spanish": "ver", "french": "voir"},
    {"spanish": "caminar", "french": "marcher"},
    {"spanish": "correr", "french": "courir"},
    {"spanish": "comer", "french": "manger"},
    {"spanish": "beber", "french": "boire"},
    {"spanish": "dormir", "french": "dormir"},
    {"spanish": "despertar", "french": "se réveiller"},
    {"spanish": "abrir", "french": "ouvrir"},
    {"spanish": "cerrar", "french": "fermer"},
    {"spanish": "entrar", "french": "entrer"},
    {"spanish": "salir", "french": "sortir"},
    {"spanish": "comprar", "french": "acheter"},
    {"spanish": "vender", "french": "vendre"},
    {"spanish": "trabajar", "french": "travailler"},
    {"spanish": "estudiar", "french": "étudier"},
    {"spanish": "aprender", "french": "apprendre"},
    {"spanish": "enseñar", "french": "enseigner"},
    {"spanish": "preguntar", "french": "demander"},
    {"spanish": "responder", "french": "répondre"},
    {"spanish": "viajar", "french": "voyager"},
    {"spanish": "vivir", "french": "vivre"},
    {"spanish": "morir", "french": "mourir"},
    {"spanish": "nacer", "french": "naître"},
    {"spanish": "jugar", "french": "jouer"},
    {"spanish": "escuela", "french": "école"},
    {"spanish": "universidad", "french": "université"},
    {"spanish": "doctor", "french": "médecin"},
    {"spanish": "enfermero", "french": "infirmier"},
    {"spanish": "hospital", "french": "hôpital"},
    {"spanish": "policía", "french": "policier"},
    {"spanish": "bombero", "french": "pompier"},
    {"spanish": "ciudad", "french": "ville"},
    {"spanish": "pueblo", "french": "village"},
    {"spanish": "calle", "french": "rue"},
    {"spanish": "parque", "french": "parc"},
    {"spanish": "plaza", "french": "place"},
    {"spanish": "iglesia", "french": "église"},
    {"spanish": "templo", "french": "temple"},
    {"spanish": "música", "french": "musique"},
    {"spanish": "canción", "french": "chanson"},
    {"spanish": "película", "french": "film"},
    {"spanish": "teatro", "french": "théâtre"},
]

def quiz_user(words):
    random.shuffle(words)
    score = 0

    for word in words:
        print(f"wath is the french word translation of {word['spanish']} ?")
        user_answer = input("Your answer").strip().lower()
        correct_answer =  word['french'].lower()

        if user_answer == correct_answer:
            print("correct!!")
            score +=1
        else :
            print(f"the correct answer is '{word['french']}'\n")  

    print(f"your score: {score}/{len(words)}")          


def main():
    print("Welcome to the languge learing flashcards app!")
    input("pleas enter to start the quiz....")
    quiz_user(words)


if __name__ == "__main__":
    main()


