# ATENÇÃO!!!!
# LEMBRE-SE DE INSTALAR AS BIBLIOTECAS caso necessário
# caso nao rode de primeira, tente denovo, e de novo
# coloque a guia em tela expandida para melhor experiência
# a imagem da arvore final fica guardada na pasta output que é criada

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
        # a altura é quantidade de arestas do nó mais profundo
        # usamos um outro metodo aqui dentro que vai rodar recursivamente
        def _altura(no):
            if no is None:
                return 0
            return 1 + max(_altura(no.esq), _altura(no.dir))
        
        resultado = _altura(self.raiz)

        # desconto 1, para dar o certo
        return resultado -1
    
    def internalPathLenght(self):
        # retorna o comprimento interno da arvre que é asoma das profundidades de todos os nós
        # a profundidade de um nó é a distancia de um no ate a raiz, que por sua vez é a quant de arestas
        # aqui tambem roda recursivamente nesse metodo
        def _ipl(no, profundidade):
            if no is None:
                return 0
            return profundidade + _ipl(no.esq, profundidade + 1) + _ipl(no.dir, profundidade + 1)
        return _ipl(self.raiz, 0)
    
    def tamanho(self):
        # retorna o número total de nos da arvore
        def _count(no):
            if no is None:
                return 0
            return 1 + _count(no.esq) + _count(no.dir)
        return _count(self.raiz)
    

    def menor(self):
        # pegar a maior chave
        atual = self.raiz
        if atual is None:
            return None
        while atual.esq is not None:
            atual = atual.esq
        return atual.info

    def maior(self):
        # pega a maior chave
        atual = self.raiz
        if atual is None:
            return None
        while atual.dir is not None:
            atual = atual.dir
        return atual.info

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



    def is_avl(self):       # para saber se é avl
        def check(node):
            if node is None:
                return 0, True
        
            left_h, left_ok = check(node.esq)
            right_h, right_ok = check(node.dir)

            height = 1 + max(left_h, right_h)
            balanced = abs(left_h - right_h) <= 1 and left_ok and right_ok

            return height, balanced            # retorna uma tupla, e o balanced é um boolean
    
        _, balanced = check(self.raiz)
        return balanced


    # fazer cada tipo de travessia da arvore
    def pre_order(self):
        res = []
        def _pre(node):
            if node:
                res.append(node.info)
                _pre(node.esq)
                _pre(node.dir)
        _pre(self.raiz)
        return res

    def in_order(self):
        res = []
        def _in(node):
            if node:
                _in(node.esq)
                res.append(node.info)
                _in(node.dir)
        _in(self.raiz)
        return res

    def post_order(self):
        res = []
        def _post(node):
            if node:
                _post(node.esq)
                _post(node.dir)
                res.append(node.info)
        _post(self.raiz)
        return res
    

    # level order é por niveis, da esquerda para a direta, raiz, depois os filhos, da querda para a direita, depois
    # os filhos desses filhos, da esquerda para a direita, sempre descendo quando ja imprimiu os desse nivel
    # e na implementacao usa uma fila de impressao para conseguir fazer certo
    def level_order(self):
        from collections import deque
        res = []
        q = deque([self.raiz])
        while q:
            node = q.popleft()
            if node:
                res.append(node.info)
                q.append(node.esq)
                q.append(node.dir)
        return res


# CRIAR INTERFACE GRAFICA

import matplotlib.pyplot as plt
import networkx as nx               # biblioteca para mexer como se fosse um grafo, com pontos e arestas
import os       # bibliotgeca para mexer com path de arquivos

# Usaremos Pillow para carregar a imagem gerada e mostrar no Tkinter
from PIL import Image, ImageTk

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
    # print(f"Imagem salva em: {out_path}")   # opcional para depuração
    return out_path


# PARA A CRIAÇÃO DA INTERFACE GUI
from tkinter import *
from tkinter import messagebox
import PIL as PIL
from PIL import Image as PilImage
from PIL import ImageTk

# Função que desenha a arvore e atualiza o widget que mostra a imagem (img_label)
def atualizar_imagem_do_canvas(img_label, max_width=700, max_height=400):
    pathh = draw_bst(arv)
    if not pathh or not os.path.exists(pathh):
        return
    try:
        img = PilImage.open(pathh)
        # redimensiona proporcionalmente para caber no label (evita imagens gigantes)
        w, h = img.size
        ratio = min(max_width / w, max_height / h, 1.0)
        new_size = (int(w * ratio), int(h * ratio))
        img = img.resize(new_size, PIL.Image.Resampling.LANCZOS)
        tkimg = ImageTk.PhotoImage(img)
        img_label.config(image=tkimg)
        img_label.image = tkimg  # manter referência para evitar garbage collection
    except Exception as e:
        print("Erro ao atualizar imagem:", e)


def add_node(website_entry, img_label):
    valor = website_entry.get()
    valor_em_int = int(valor)
    if valor == "" or valor_em_int < 0:
        messagebox.showwarning("Erro", "Digite algum numero inteiro natural para ser a Chave!")
        return
    try:
        valor = int(valor)
    except:
        messagebox.showerror("Erro", "Digite um numero inteiro natural!")
        return

    arv.put(valor)
    atualizar_imagem_do_canvas(img_label)  # Agora atualiza o label com a imagem mais recente
    website_entry.delete(0, END)
    # para zerar o campo onde preenche com o valor a ser adicionado



# para atualizar os dados da bst, os dados nas labels
def atualizar_dados_bst():
    tamanho = arv.tamanho()
    altura = arv.altura()
    menor = arv.menor()
    maior = arv.maior()
    ipl = arv.internalPathLenght()

    tam_label.config(text=f"Tamanho: {tamanho}")
    alt_label.config(text=f"Altura: {altura}")
    smaller_label.config(text=f"Menor elemento: {menor}")
    bigger_label.config(text=f"Maior elemento: {maior}")
    ipl_label.config(text=f"Internal Path Lenght: {ipl}")


# metodos para os botoes usarem, e esses metodos que os botoes chamarem, é que vao chamar outro s metodos envolvidos 
# e nos dar o que queresmos
def descobrir_avl():
    if arv.isEmpty():
        messagebox.showinfo("AVL", "A árvore está vazia.")
        return

    if arv.is_avl():
        messagebox.showinfo("AVL", "A árvore É AVL")
    else:
        messagebox.showwarning("AVL", "A árvore NÃO é AVL")


def four_percursos():
    if arv.isEmpty():
        messagebox.showinfo("Percursos", "Árvore vazia.")
        return

    msg = (
        f"Pré-Ordem: {arv.pre_order()}\n"
        f"Em Ordem: {arv.in_order()}\n"
        f"Pós-Ordem: {arv.post_order()}\n"
        f"Por Nível: {arv.level_order()}"
    )

    messagebox.showinfo("Percursos da Árvore", msg)



if __name__=="__main__":
    arv = BST()

    # criar
    window = Tk()
    window.title("Criador de BST")
    window.config(padx=192, pady=108)   

    
    # label do campoo de input
    website_label = Label(text="Chave:")
    website_label.grid(row=0, column=0, sticky=W)

    # campo de input
    website_entry = Entry(width=35)
    website_entry.grid(row=0, column=0, columnspan=1)
    website_entry.focus()

    # botao de adicionar
    add_button = Button(text="Adicionar Node", width=30, command=lambda: add_node(website_entry, img_label))
    add_button.grid(row=1, column=0, columnspan=1, pady=(8,0))

    # um canvas, "quadro" "pintura" para poder jogar as imagens atualizadas da BST
    img_label = Label(window, bd=2, relief="sunken")
    img_label.grid(row=2, column=0, columnspan=3, pady=(10,0))


    # infos da bst
    tam_label = Label(text="Tamanho: ")
    tam_label.grid(row=1, column=5, columnspan=1)

    alt_label = Label(text="Altura: ")
    alt_label.grid(row=1, column=6, columnspan=1)

    smaller_label = Label(text="Menor elemento: ")
    smaller_label.grid(row=1, column=7, columnspan=1)

    bigger_label = Label(text="Maior elemento: ")
    bigger_label.grid(row=2, column=5, columnspan=1)

    ipl_label = Label(text="Comprimento interno da árvore: ")
    ipl_label.grid(row=2, column=6, columnspan=1)


    # botao de atualizar os dados da tabela
    atualizar_button = Button(text="Atualizar dados", width=20, command=lambda: atualizar_dados_bst())
    atualizar_button.grid(row=2, column=7, pady=(5,0))

    # botao de saber se é AVL
    is_avl_button = Button(text="Descobrir se é AVL", width=20, command=lambda: descobrir_avl())
    is_avl_button.grid(row=3, column=5, pady=(5,0))

    # botao para mostrar os 4 percursos
    four_percursos_button = Button(text="Ver os 4 percursos da árvore", width=20, command=lambda: four_percursos())
    four_percursos_button.grid(row=3, column=6, pady=(5,0))

    # so as observacoes
    website_bst_rules = Label(text=">Não aceita chaves(nodes) repetidos" \
        "\n>Quando um repetido é inserido, ele simplesmente não aparece" \
        "\n>Usar em tela expandida é melhor" \
        "\n>A BST final fica salva em uma pasta chamada output" \
        "\n>Essa implementação só aceita números *Naturais*" \
        "\n>Segundo os Axiomas de Peano, o zero é incluído no" \
        "\nconjunto dos números naturais, e a orientação definiu" \
        "\nque os naturais fossem usados")
    
    website_bst_rules.grid(row=3, column=0, sticky=W)




    window.mainloop()
