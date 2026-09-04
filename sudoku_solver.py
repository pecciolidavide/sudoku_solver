#!/usr/bin/env python3

# SudokuNumero10 = Sudoku("4.8..2..7.5.6.3.48..9847....75921463291364875346785192514236789.8...9.349..4.8...")

class Sudoku(object):
    sudoku_matrix = [[0,0,0,0,0,0,0,0,0], # elementi del mio sudoku
                     [0,0,0,0,0,0,0,0,0],
                     [0,0,0,0,0,0,0,0,0],
                     [0,0,0,0,0,0,0,0,0],
                     [0,0,0,0,0,0,0,0,0],
                     [0,0,0,0,0,0,0,0,0],
                     [0,0,0,0,0,0,0,0,0],
                     [0,0,0,0,0,0,0,0,0],
                     [0,0,0,0,0,0,0,0,0]]

    # costruttore del sudoku. prende in
    # input una stringa di 81 caratteri (concatenazione delle rige)
    # dove gli spazi vuoti sono "." oppure "0"
    def __init__(self, stringa):
        riga = 0
        colonna = 0
        for i in range(81):
            # print(list(stringa)[i])
            if list(stringa)[i] == ".":
                pass
            else:
                self.sudoku_matrix[riga][colonna] = int(list(stringa)[i])
            i += 1
            if colonna == 8:
                riga += 1
                colonna = 0
            else:
                colonna += 1

    # stampa il sudoku
    def print(self):
        divisor = "-------------------------"
        print(divisor)
        for riga in range(0,9):
            toprint = "| "
            for colonna in range(0,9):
                numero = self.sudoku_matrix[riga][colonna]
                if numero == 0:
                    toprint += "  "
                else:
                    toprint += str(numero) + " "
                if (colonna + 1) % 3 == 0:
                    toprint += "| "
            print(toprint)
            if (riga + 1) % 3 == 0: # stampa il divisore ogni tre righe
                print(divisor)

    # metodo per impostare un singolo elemento del sudoku
    def __setitem__ (self, index, value):
        riga, colonna = index
        self.sudoku_matrix[int(riga) - 1][int(colonna) - 1] = value
    def __getitem__ (self, index):
        riga, colonna = index
        return self.sudoku_matrix[int(riga) - 1][int(colonna) - 1]

    # metodo per ottenere tutti i numeri "possibili" di una cella (riga, colonna)
    def get_preemptive(self, riga, colonna):
        preemptive = {1,2,3,4,5,6,7,8,9}
        if self[riga,colonna] != 0:
            return self[riga,colonna]
        else:
            for j in range(9): # controllo la riga
                preemptive.discard(self[riga, j])
            for i in range(9): # controllo la colonna
                preemptive.discard(self[i, colonna])

            cell_y = ((riga - 1) // 3) * 3
            cell_x = ((colonna - 1) // 3) * 3

            for i in range(1,4): # controllo la cella
                for j in range(1,4):
                    preemptive.discard(self[cell_y + i, cell_x + j])
            return preemptive
    def first_simplify(self, riga, colonna):
        preemptive = self.get_preemptive(riga, colonna)
        if type(preemptive) == int:
            pass
        else:
            if len(preemptive) == 1:
                self[riga,colonna] = list(preemptive)[0]

    def isSolved(self):
        sum = 0
        for i in range(1,10):
            for j in range(1,10):
                sum += self[i,j]
        if sum == 405:
            return True
        else:
            return False


A = Sudoku(".259.4...76...5.4.1.9.6.3..2..14..65..43762..68..29..3..6.9.5.7.3.6...24...7.369.")
A.print()
tentativo = 0

while not A.isSolved():
    for i in range(0,9):
        for j in range(0,9):
            A.first_simplify(i,j)
    tentativo += 1

A.print()
print("Ci sono voluti " + str(tentativo) + " tentativi")
