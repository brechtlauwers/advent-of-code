import networkx as nx

with open("input.txt") as file_in:
    lines = []
    for line in file_in:
        lines.append(line.strip())

g = nx.Graph()

for conn in lines:
    n1, rest = conn.split("-")
    rest = rest.split(",")

    for n2 in rest:
        g.add_edge(n1, n2)

min_ecc = (100, "0")

for n in g.nodes():
    ecc = nx.eccentricity(g, v=n)
    if int(ecc) < int(min_ecc[0]):
        min_ecc = (ecc, n)

print(min_ecc[1])
