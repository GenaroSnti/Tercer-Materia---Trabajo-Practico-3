import requests
import json
import os

def isPrime(num):
    if num < 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True


def posts():
    while True:
        n = input("Fede insertate el número de posts que queres entre 1 y 100: ")

        if not n.isdigit():
            print("Error: Fede ingresate un número entero")
            continue

        n = int(n)

        if n < 1 or n > 100:
            print("Error: Fede tiene que ser un número entre 1 y 100")
            continue

        return n


def obtener_contador():
    if not os.path.exists("Downloads"):
        os.makedirs("Downloads")

    counter_path = os.path.join("Downloads", "counter.txt")

    if not os.path.exists(counter_path):
        with open(counter_path, "w") as f:
            f.write("1")
        return 1

    with open(counter_path, "r") as f:
        value = int(f.read().strip())

    new_value = value + 1

    with open(counter_path, "w") as f:
        f.write(str(new_value))

    return new_value


def main():
    print("──── ୨ Tercer Materia - Trabajo Práctico 3 ୧ ────")

    n = posts()

    url = "https://jsonplaceholder.typicode.com/posts"
    respuesta = requests.get(url)

    if respuesta.status_code != 200:
        print("Fede tira error al conectar con la API")
        return

    posts_data = respuesta.json()[:n]

    prime_posts = {}
    non_prime_posts = {}

    for post in posts_data:
        post_id = post["id"]
        if isPrime(post_id):
            prime_posts[post_id] = post
        else:
            non_prime_posts[post_id] = post

    counter = obtener_contador()

    primes_file = f"dl{counter}Primes.json"
    non_primes_file = f"dl{counter}NotPrimes.json"

    primes_path = os.path.join("Downloads", primes_file)
    non_primes_path = os.path.join("Downloads", non_primes_file)

    with open(primes_path, "w") as f:
        f.write(json.dumps(prime_posts, indent=4))

    with open(non_primes_path, "w") as f:
        f.write(json.dumps(non_prime_posts, indent=4))

    print("Fede ya se generaron los archivos correctamente en el directorio Downloads")


if __name__ == "__main__":
    main()
