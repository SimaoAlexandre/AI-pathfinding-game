from searchPlus import *

# predefinição de um mundo inicial simples:
line1 = "= = = = = = =\n"
line2 = "= x . . . . =\n"
line3 = "= . . . = . =\n"
line4 = "= . . . = . =\n"
line5 = "= = = . = . =\n"
line6 = "= @ . . . . =\n"
line7 = "= = = = = = =\n"
grid = line1 + line2 + line3 + line4 + line5 + line6 + line7

class MundoLagarta(Problem):

    def __init__(self, mundo=grid):
        lines = mundo.strip().split("\n")
        self.grelha = [line.split() for line in (lines)]
        self.cabeca = None
        self.maca = None 
        self.corpo = set()
        self.paredes = set()
        tabuleiro = mundo.strip().split("\n")
        
        for i, line in enumerate(reversed(tabuleiro)):
            for j, char in enumerate(line.split()):
                if char == "@" :
                    self.cabeca= (j,i)
                if char == "x" :
                    self.maca = (j,i)
                if char == "=" : 
                    self.paredes.add((j,i))
                if char == "o" : 
                    self.corpo.add((j,i))
                    
        self.initial = (self.cabeca, 0, self.corpo)
                    
            
    def actions (self, state):
        cabeca, esforco, corpo = state
        moves = [];
        i, j = cabeca
        apoios = self.paredes | corpo
        if (i, j-1) not in apoios:
            return ["B"]
        else:
            if (i, j+1) not in apoios and esforco < 3:
                moves.append("C")
            if (i+1, j) not in apoios:
                if (i+1, j-1) in apoios or esforco == 0:
                    moves.append("D")
            if (i-1, j) not in apoios:
                if (i-1, j-1) in apoios or esforco == 0:
                    moves.append("E")
            
        return moves
            
        
    def result(self, state, action):
        cabeca, esforco, corpo = state
        i, j = cabeca
        novo_corpo = corpo | {(i, j)}
        apoios = self.paredes | corpo
        
        if action == "B":
            nova_cabeca = (i, j-1)
        elif action == "C":
            nova_cabeca = (i, j+1)
        elif action == "D":
            nova_cabeca = (i+1, j)
        elif action == "E":
            nova_cabeca = (i-1, j)
    
        if action == "C":
            novo_esforco = esforco + 1
        elif action == "B" or action == "D" or action == "E":
            new_i, new_j = nova_cabeca
            if (new_i, new_j-1) in apoios:
                novo_esforco = 0
            else:
                novo_esforco = esforco
    
        return (nova_cabeca, novo_esforco, novo_corpo)

        
    def goal_test (self, state):
        cabeca, _, _ = state
        
        return cabeca == self.maca


    def display (self, state):
        cabeca, esforco, corpo = state
        board_copy = [row[:] for row in self.grelha]
        for (i, j) in corpo:
            board_copy[len(self.grelha) - 1 - j][i] = "o" 
             
        i, j = cabeca 
        board_copy[len(self.grelha) - 1 - j][i] = "@"
        return "\n".join(" ".join(row) for row in board_copy) + "\n"
            

    def executa(self, state, actions_list, verbose=False):
        """Executa uma sequência de ações a partir do estado, devolvendo o triplo formado pelo estado 
        final, o custo acumulado e o booleano que indica se o objectivo foi ou não atingido. Se o
        objectivo for atingido antes da sequência ser toda executada, devolve-se o estado e o custo
        corrente. Há o modo verboso e o não verboso, este último selecionado por defeito."""
        cost = 0
        for a in actions_list:
            seg = self.result(state,a)
            cost = self.path_cost(cost,state,a,seg)
            state = seg
            obj = self.goal_test(state)
            if verbose:
                print('Ação:', a)
                print(self.display(state),end='')
                print('Custo Total:',cost)
                print('Atingido o objetivo?', obj)
                print()
            if obj:
                break
        return (state, cost, obj)
    

