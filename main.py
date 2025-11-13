from math import sqrt
from operator import itemgetter


def leggi_drones(nome_file):
    lista_drones = []

    with open(nome_file, 'r', encoding='utf-8') as f:
        for line in f:
            campi = line.rstrip().split(':')
            lista_fermate = campi[1].split(',')
            drone = {'ID': campi[0],
                     'lista_fermate': lista_fermate}
            lista_drones.append(drone)

    #print('lista droni --->', lista_drones)
    return lista_drones


def leggi_stop(nome_file):
    lista_fermate = []

    with open(nome_file, 'r', encoding='utf-8') as f:
        for line in f:
            campi = line.rstrip().split(':')
            coordinata = campi[1].split(',')
            fermate = {'nome': campi[0],
                       'x': int(coordinata[0]),
                       'y': int(coordinata[1])}
            lista_fermate.append(fermate)

    #print('lista fermate --->', lista_fermate)
    return lista_fermate


def calcola_traiettorie(l_drones, l_stop):
    # per ogni drone devo calcolare la distanza percorsa
    lista_traiettorie = []
    for drone in l_drones:
        distanza = 0
        precedente = drone['lista_fermate'][0]
        for i in range(1, len(drone['lista_fermate'])):
            attuale = drone['lista_fermate'][i]
            for stop in l_stop:
                if stop['nome'] == precedente:
                    x_prec = stop['x']
                    y_prec = stop['y']
                if stop['nome'] == attuale:
                    x_att = stop['x']
                    y_att = stop['y']
            distanza += sqrt((x_att - x_prec) ** 2 + (y_att - y_prec) ** 2)
            precedente = attuale

        # print(distanza)

        diz = {'ID': drone['ID'],
               'distanza': distanza,
               'n_fermate': len(drone['lista_fermate']) - 1,
               'rapporto': distanza / len(drone['lista_fermate'])}
        lista_traiettorie.append(diz)

    #print(lista_traiettorie)

    massimo = max(lista_traiettorie, key=itemgetter('rapporto'))

    print(f"highest battery capacity for {massimo['ID']}")
    print(f"Total distance = {massimo['distanza']}")
    print(f"number of stops = {massimo['n_fermate']}")


def main():
    try:
        lista_drones = leggi_drones('drones.txt')
        lista_fermate = leggi_stop('stop.txt')
    except FileNotFoundError:
        print("File non trovato")

    calcola_traiettorie(lista_drones, lista_fermate)


main()
