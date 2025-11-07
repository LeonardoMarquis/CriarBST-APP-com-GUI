



class Node:
    def __init__(self, valor):
        self.info = valor
        self.fator = 0
        self.esq = self.dir = None

class BST:
    def __init__(self):
        self.raiz = None
        self.n = 0
    def inserir(self, x, valor):
        if x == None:
            return Node(valor)
        else:
            if valor < x.info:
                x.esq = self.inserir(x.esq, valor)
            elif valor > x.info:
                x.dir = self.inserir(x.dir, valor)
            return x

    def put(self, valor): #Inserir Node na arvore
        self.raiz = self.inserir(self.raiz, valor)

    def get(self, valor): #Buscar chave na árvore
        pass
    def altura(self):
        pass
    def compInterno(self):
        pass
    def tamanho(self):
        pass
    def isEmpty(self):
        return self.raiz==None

    def mostrar(self, x):
        if x != None:
            self.mostrar(x.esq)
            print(x.info, end=" ")
            self.mostrar(x.dir)

    def show(self):
        if self.raiz != None:
            self.mostrar(self.raiz)
        else:
            print("Arvore vazia")



# CRIAR INTERFACE GRAFICA

import matplotlib.pyplot as plt
import networkx as nx               # biblioteca para mexer como se fosse um grafo, com pontos e arestas
import os       # bibliotgeca para mexer com path de arquivos



def build_graph(node, G=None):      # vou transformar cada um dos meus nos em um ponto de grafo, com esq e dir
                                # o G é o grafo
                                # essa funcao vai ser recusrisva
    if G is None:
        G = nx.DiGraph()
    if node is None:
        return G
    
    G.add_node(str(node.info))              # adiciona o no grafo
    if node.esq:
        G.add_edge(str(node.info), str(node.esq.info))          # cria uma linha, aresta entre o atual e o respectivo node.esq dele
        build_graph(node.esq, G)                                # faz recursao e constroi de novo so que o o dir dele
    
    if node.dir:
        G.add_edge(str(node.info), str(node.dir.info))          # aqui do mesmo jeito, cria uma aresta entre o normal e o node.dir
        build_graph(node.dir, G)                                # e cria o grafo do node dir que estamos mexendo
    return G

    # entao retorna o G final, que é um grafo com os vertices e arestas feitas

    #------------------------------------------------------------------------------
    # para calcular e criar as coordenadas para os nós das arvore temos o Compute_positiosn

    # o x e o y sao as coordenadas iniciais, level gap é a distancia horizontal entre os nós
    # positions é para guardar o nome de cada node; o depth guarda o tamanho vertical da arvore
def compute_positions(node, x=0, y=0, level_gap_x= 2.0, positions = None, depth=0):
    if positions is None:
        positions = {}
    if node is None:            # se o node em questao é nulo, vai retornar o que tem dentro
        return positions, x 
    

    # faz tudo aqui com recursao, mas primeiro sempre vai resolver os mais da esquerda
    # calcula posicao e as posicoes dos nodes da subarvore da esquerda
    # calcula a posicao dos filhos da esquerda, nodes da esquerda
    positions, x = compute_positions(node.esq, x, y-1, level_gap_x, positions, depth + 1)

    # calcula posicao do no atual
    positions[str(node.info)] = (x, -depth)         # para empilhar os niveis da arvore para baixo
    x += level_gap_x                            # moe o x para a direita do proximo node

    # calcula posicao do no da dir
    positions, x = compute_positions(node.dir, x, y-1, level_gap_x, positions, depth + 1)
    return positions, x



    # para criar o grafico e depois salvar como imagem
def draw_bst(bst, file_name="arv_img.png", out_dir=None):
    """Desenha e salva a BST. Se out_dir for None, cria './output' no cwd."""
    if bst.raiz is None:
        print("Árvore vazia")
        return None

    # para definir o dirtorio que salvará a imagem
    if out_dir is None:
        out_dir = os.path.join(os.getcwd(), "output")       # o os.getcwd() pega o diretorio que esta executando o codigo
                                                        # e esse os.path.join vai criar uma pasta, e como tem o diretorio que esta rodando o codigo e o 
                                                        # nome output, vai definir uma pasta 'output' para guardar o re
                                                        # sultado
    os.makedirs(out_dir, exist_ok=True)         # de fato cria a pasta com as infos guardadas em out_dir



    G = build_graph(bst.raiz)                       # chama a funcao de criar o grafico
    pos, _ = compute_positions(bst.raiz)            # computad as posicoes dos nodes

    fig, ax = plt.subplots(figsize=(9,6))               # cria uma figura e um eixo para desenhar a imagem
    nx.draw(G, pos, with_labels=True, arrows=False, node_size=800,                  # arrows sao so uma pontinhas de seta de um node para outro
            node_color="lightgreen", font_size=10, ax=ax)                   # configszinhas, ax = ax, é apra poder desenhar so dentro do eixo que ja tinha criado antes
    ax.set_title("Binary Search Tree - Construída")                                 # titulo da imagem, que esta na imagem
    ax.axis('off')              # remove o eixo numerico para parecer uma arvore mesomo

                                                # o out dir é so para a pasta, o out path é para o diretorio com a pasta e como o nome final do arquivo tambem
    out_path = os.path.join(out_dir, file_name)             # define onde sera colocado o arquivo final
    plt.savefig(out_path, bbox_inches='tight')                  # saalva de fato a imagem no path, e o bbox_inches= é para forcar salvar dentro do limite e de modo apertado
                                                                # para  preencher todo o espaço limitado
    plt.close(fig)
    print(f"Imagem salva em: {out_path}")
    return out_path


# PARA A CRIAÇÃO DA INTERFACE GUI
from tkinter import *
from tkinter import messagebox


if __name__=="__main__":
    arv = BST()


    window = Tk()
    window.title("Criador de BST")
    window.config(padx=190, pady=100)
    

    website_label = Label(text="Valor:")
    website_label.grid(row=2, column=0)

    website_entry = Entry(width=35)
    website_entry.grid(row=4, column=1, columnspan=2)
    website_entry.focus()

    n = website_entry.get()

    add_button = Button(text="Adicionar Node", width=30, command= arv.put(n))
    add_button.grid(row=4, column=1, columnspan=2)



    window.mainloop()

