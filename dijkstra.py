import heapq

grafo = {}


def adicionar_estrada(a, b, km):
    """Cria uma estrada de mão dupla entre duas cidades."""
    grafo.setdefault(a, []).append((b, km))
    grafo.setdefault(b, []).append((a, km))

adicionar_estrada("Volta Redonda", "Barra Mansa", 10)
adicionar_estrada("Volta Redonda", "Barra do Piraí", 20)
adicionar_estrada("Barra Mansa", "Resende", 30)
adicionar_estrada("Resende", "Itatiaia", 12)
adicionar_estrada("Barra do Piraí", "Piraí", 15)
adicionar_estrada("Barra do Piraí", "Valença", 40)
adicionar_estrada("Barra do Piraí", "Vassouras", 40)
adicionar_estrada("Valença", "Vassouras", 60)

adicionar_estrada("Piraí", "Nova Iguaçu", 75)
adicionar_estrada("Itatiaia", "Nova Iguaçu", 125)
adicionar_estrada("Nova Iguaçu", "Rio de Janeiro", 35)
adicionar_estrada("Vassouras", "Três Rios", 45)
adicionar_estrada("Três Rios", "Petrópolis", 55)
adicionar_estrada("Petrópolis", "Rio de Janeiro", 65)
adicionar_estrada("Rio de Janeiro", "Niterói", 20)

adicionar_estrada("Barra Mansa", "Angra dos Reis", 100)
adicionar_estrada("Angra dos Reis", "Paraty", 95)
adicionar_estrada("Angra dos Reis", "Rio de Janeiro", 150)


def dijkstra(grafo, origem, destino):
    """Retorna (distância total, lista com o caminho) entre origem e destino."""
    fila = [(0, origem)] 
    distancias = {cidade: float("inf") for cidade in grafo}
    distancias[origem] = 0
    anterior = {}  

    while fila:
        dist_atual, atual = heapq.heappop(fila)

        if atual == destino:
            break
        if dist_atual > distancias[atual]:
            continue  

        for vizinho, peso in grafo[atual]:
            nova_dist = dist_atual + peso
            if nova_dist < distancias[vizinho]:
                distancias[vizinho] = nova_dist
                anterior[vizinho] = atual
                heapq.heappush(fila, (nova_dist, vizinho))

    if distancias[destino] == float("inf"):
        return float("inf"), []

    caminho = [destino]
    while caminho[-1] != origem:
        caminho.append(anterior[caminho[-1]])
    caminho.reverse()

    return distancias[destino], caminho


def km_entre(a, b):
    """Distância direta de uma estrada entre duas cidades vizinhas."""
    return next(km for vizinha, km in grafo[a] if vizinha == b)


def escolher_cidade(mensagem, cidades):
    """Pede ao usuário o número de uma cidade, repetindo até ser válido."""
    while True:
        entrada = input(mensagem).strip()
        if entrada.isdigit() and 1 <= int(entrada) <= len(cidades):
            return cidades[int(entrada) - 1]
        print("Opção inválida. Digite um dos números da lista.")


def mostrar_cidades(cidades):
    print("\nCidades disponíveis:")
    for i, cidade in enumerate(cidades, start=1):
        print(f"  {i:2}. {cidade}")


def main():
    cidades = sorted(grafo)

    print("=== Rotas entre cidades (Algoritmo de Dijkstra) ===")

    while True:
        mostrar_cidades(cidades)
        origem = escolher_cidade("\nDigite o número da cidade de PARTIDA: ", cidades)
        destino = escolher_cidade("Digite o número da cidade de CHEGADA: ", cidades)

        if origem == destino:
            print("\nA origem e o destino são a mesma cidade!")
        else:
            distancia, caminho = dijkstra(grafo, origem, destino)
            if not caminho:
                print(f"\nNão existe rota entre {origem} e {destino}.")
            else:
                print(f"\nMenor rota de {origem} até {destino}:")
                for a, b in zip(caminho, caminho[1:]):
                    print(f"  {a} -> {b} ({km_entre(a, b)} km)")
                print(f"Distância total: {distancia} km")

        continuar = input("\nDeseja calcular outra rota? (s/n): ").strip().lower()
        if continuar != "s":
            print("Encerrando. Até mais!")
            break


if __name__ == "__main__":
    main()