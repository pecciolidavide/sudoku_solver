#!/usr/bin/env python3

import copy                     # To preserve an instance of "self" within the method "last_algorithm"
import sys                      # input-output

class Sudoku(object):
    # costruttore del sudoku. prende in
    # input una stringa di 81 caratteri (concatenazione delle rige)
    # dove gli spazi vuoti sono "." oppure "0"
    def __init__(self, stringa):
        self.sudoku_matrix = [[0,0,0,0,0,0,0,0,0], # elementi del mio sudoku
                         [0,0,0,0,0,0,0,0,0],
                         [0,0,0,0,0,0,0,0,0],
                         [0,0,0,0,0,0,0,0,0],
                         [0,0,0,0,0,0,0,0,0],
                         [0,0,0,0,0,0,0,0,0],
                         [0,0,0,0,0,0,0,0,0],
                         [0,0,0,0,0,0,0,0,0],
                         [0,0,0,0,0,0,0,0,0]]
        self.sudoku_preemptive = [[{0},{0},{0},{0},{0},{0},{0},{0},{0}],
                             [{0},{0},{0},{0},{0},{0},{0},{0},{0}],
                             [{0},{0},{0},{0},{0},{0},{0},{0},{0}],
                             [{0},{0},{0},{0},{0},{0},{0},{0},{0}],
                             [{0},{0},{0},{0},{0},{0},{0},{0},{0}],
                             [{0},{0},{0},{0},{0},{0},{0},{0},{0}],
                             [{0},{0},{0},{0},{0},{0},{0},{0},{0}],
                             [{0},{0},{0},{0},{0},{0},{0},{0},{0}],
                             [{0},{0},{0},{0},{0},{0},{0},{0},{0}]]
        riga = 0
        colonna = 0
        for i in range(81):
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
        self.initiate_preemptive()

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

    # stampa i suggerimenti
    def print_preemptive(self):
        for riga in range(9):
            print(self.sudoku_preemptive[riga])

    # metodo per impostare/vedere un singolo elemento del sudoku
    def __setitem__ (self, index, value): # riga e colonna da 1 a 9
        riga, colonna = index
        self.sudoku_matrix[int(riga) - 1][int(colonna) - 1] = value
        self.sudoku_preemptive[int(riga) - 1][int(colonna) - 1] = value
        self.check_preemptive()

    def __getitem__ (self, index): # riga e colonna da 1 a 9
        riga, colonna = index
        return self.sudoku_matrix[int(riga) - 1][int(colonna) - 1]

    # metodo per ottenere tutti i numeri "possibili" di una cella (riga, colonna)
    def get_first_cell_preemptive(self, riga, colonna): # riga e colonna da 1 a 9
        preemptive = {1,2,3,4,5,6,7,8,9}
        if self[riga,colonna] != 0:
            return self[riga,colonna]
        else:
            for j in range(1,10): # controllo la riga
                preemptive.discard(self[riga, j])
            for i in range(1,10): # controllo la colonna
                preemptive.discard(self[i, colonna])

            cell_y = ((riga - 1) // 3) * 3
            cell_x = ((colonna - 1) // 3) * 3

            for i in range(1,4): # controllo la cella
                for j in range(1,4):
                    preemptive.discard(self[cell_y + i, cell_x + j])
            return preemptive

    def initiate_cell_preemptive(self, riga, colonna):
        self.sudoku_preemptive[riga-1][colonna-1] = self.get_first_cell_preemptive(riga, colonna)

    def initiate_preemptive(self):
        for riga in range(1,10):
            for colonna in range(1,10):
                self.initiate_cell_preemptive(riga, colonna)

    # Funzione per stabilire se il sudoku è risolto
    def isSolved(self):
        sum = 0
        for i in range(1,10):
            for j in range(1,10):
                sum += self[i,j]
        if sum == 405:
            return True
        else:
            return False

    def cell_isSolved(self, riga, colonna): # righe e colonne vanno da 1 a 9
        if type(self.sudoku_preemptive[riga-1][colonna-1]) == int:
            return True
        else:
            return False

    # CHECK preemptive (rimuove argomenti noti)

    def check_preemptive(self):
        for riga in range(1,10):
            for colonna in range(1,10):
                if self.cell_isSolved(riga,colonna) == True:
                    pass
                else:
                    preemptive = self.sudoku_preemptive[riga-1][colonna-1]
                    for j in range(1,10): # controllo la riga
                        preemptive.discard(self[riga, j])
                    for i in range(1,10): # controllo la colonna
                        preemptive.discard(self[i, colonna])

                    cell_y = ((riga - 1) // 3) * 3
                    cell_x = ((colonna - 1) // 3) * 3

                    for i in range(1,4): # controllo la cella
                        for j in range(1,4):
                            preemptive.discard(self[cell_y + i, cell_x + j])
                    self.sudoku_preemptive[riga-1][colonna-1] = preemptive

    # ALGORITMO BASE
    # Controlla se in una cella c'è solo un suggerimento, e lo sostituisce
    def cell_solved(self, riga, colonna): # righe e colonne vanno da 1 a 9
        preemptive = self.sudoku_preemptive[riga - 1][colonna - 1]
        if type(preemptive) == int:
            pass
        else:
            if len(preemptive) == 1:
                valore = list(preemptive)[0]
                self[riga,colonna] = valore
                self.sudoku_preemptive[riga - 1][colonna - 1] = valore

    # Applica l'algoritmo "cell_singles" ad ogni cella
    def global_solved(self):
        for i in range(1,10):
            for j in range(1,10):
                self.cell_solved(i,j)

    # ALGORITMO 1 # TODO non funziona
    def cell_single(self, riga, colonna): # righe e colonne vanno da 1 a 9
        # ROW
        if self.cell_isSolved(riga,colonna) == False:
            for numero in range(1,10):
                compare = 0
                if numero in self.sudoku_preemptive[riga - 1][colonna - 1]:
                    for c in range(1,10):
                        if c != colonna: # controllo solo le celle DIVERSE dalla mia
                            if self.cell_isSolved(riga,c):
                                if self[riga,c] == numero:
                                    compare += 1
                            else:
                                if numero in self.sudoku_preemptive[riga - 1][c - 1]:
                                    compare += 1
                    if compare == 0:
                        self[riga,colonna] = numero
                        return
                else:
                    pass
        # Colonna
        if self.cell_isSolved(riga,colonna) == False:
            for numero in range(1,10):
                compare = 0
                if numero in self.sudoku_preemptive[riga - 1][colonna - 1]:
                    for r in range(1,10):
                        if r != riga: # controllo solo le celle DIVERSE dalla mia
                            if self.cell_isSolved(r,colonna):
                                if self[r,colonna] == numero:
                                    compare += 1
                            else:
                                if numero in self.sudoku_preemptive[r-1][colonna-1]:
                                    compare += 1
                    if compare == 0:
                        self[riga,colonna] = numero
                        return
                else:
                    pass
        # BOX
        if self.cell_isSolved(riga,colonna) == False:
            for numero in range(1,10):
                compare = 0
                if numero in self.sudoku_preemptive[riga-1][colonna-1]:
                    for r in range(1,10):
                        for c in range(1,10):
                            if same_block_different(r,c,riga,colonna):
                                if self.cell_isSolved(r,c):
                                    if self[r,c] == numero:
                                        compare += 1
                                else:
                                    if numero in self.sudoku_preemptive[r-1][c-1]:
                                        compare += 1
                    if compare == 0:
                        self[riga,colonna] = numero
                        return

    def global_single(self):
        for i in range(1,10):
            for j in range(1,10):
                self.cell_single(i,j)
        self.check_preemptive()


    # ALGORITMO 2: Naked pairs

    def naked_pairs_rows(self):
        for riga in range(1,10):
            for c1 in range(1,10):
                if self.cell_isSolved(riga,c1) == False:
                    if len(self.sudoku_preemptive[riga-1][c1-1]) == 2:
                        for c2 in range(1,10):
                            if self.cell_isSolved(riga,c2) == False and c1 != c2:
                                if len(self.sudoku_preemptive[riga-1][c2-1]) == 2:
                                    if self.sudoku_preemptive[riga-1][c2-1] == self.sudoku_preemptive[riga-1][c1-1]:
                                        for c in range(1,10):
                                            if c != c1 and c != c2:
                                                if self.cell_isSolved(riga,c) == False:
                                                    for numero in self.sudoku_preemptive[riga-1][c2-1]:
                                                        self.sudoku_preemptive[riga - 1][c - 1].discard(numero)
    def naked_pairs_column(self):
        for colonna in range(1,10):
            for r1 in range(1,10):
                if self.cell_isSolved(r1,colonna) == False:
                    if len(self.sudoku_preemptive[r1-1][colonna-1]) == 2:
                        for r2 in range(1,10):
                            if self.cell_isSolved(r2,colonna) == False and r1 != r2:
                                if len(self.sudoku_preemptive[r2-1][colonna-1]) == 2:
                                    if self.sudoku_preemptive[r1-1][colonna-1] == self.sudoku_preemptive[r2-1][colonna-1]:
                                        for r in range(1,10):
                                            if r != r1 and r != r2:
                                                if self.cell_isSolved(r,colonna) == False:
                                                    for numero in self.sudoku_preemptive[r2-1][colonna-1]:
                                                        self.sudoku_preemptive[r - 1][colonna - 1].discard(numero)
    def naked_pairs_box(self):
        for riga in range(1,10):
            for colonna in range(1,10):
                if self.cell_isSolved(riga,colonna) == False:
                    if len(self.sudoku_preemptive[riga-1][colonna-1]) == 2:
                        for r1 in range(1,10):
                            for c1 in range(1,10):
                                if same_block_different(riga,colonna,r1,c1) and self.cell_isSolved(r1,c1) == False:
                                    if len(self.sudoku_preemptive[r1-1][c1-1]) == 2:
                                        if self.sudoku_preemptive[r1-1][c1-1] == self.sudoku_preemptive[riga-1][colonna-1]:
                                            for el_riga in range(1,10):
                                                for el_colonna in range(1,10):
                                                    if same_block_different(riga,colonna,el_riga,el_colonna) and same_block_different(r1,c1,el_riga,el_colonna):
                                                        if self.cell_isSolved(el_riga, el_colonna) == False:
                                                            for numero in self.sudoku_preemptive[r1-1][c1-1]:
                                                                self.sudoku_preemptive[el_riga-1][el_colonna-1].discard(numero)

    def global_nakedpairs(self):
        self.naked_pairs_rows()
        self.naked_pairs_column()
        self.naked_pairs_box()
        self.global_solved()
        self.global_single()

    # REDUCING WHOLE SUDOKU (all the algorithms but the last)
    def reduce(self):
        while True:
            C = self
            self.global_solved()
            self.global_single()
            self.global_nakedpairs()
            # TODO aggiungere tutti i vari algoritmi
            if C == self:
                break

    def last_algorithm(self):
        # Attempt standard logical reduction first
        self.reduce()

        # Base case: if the board is solved, stop and return True
        if self.isSolved():
            return True

        for riga in range(1, 10):
            for colonna in range(1, 10):
                # Find the first unsolved cell
                if not self.cell_isSolved(riga, colonna):

                    # Test each valid candidate for this cell
                    for numero in self.sudoku_preemptive[riga-1][colonna-1]:
                        # 1. Create a fully independent copy of the current Sudoku state
                        Sudoku_Temp = copy.deepcopy(self)

                        # 2. Apply the guessed number to the copy
                        Sudoku_Temp[riga, colonna] = numero

                        # 3. Recursively attempt to solve the rest of the board using the copy
                        if Sudoku_Temp.last_algorithm():
                            # 4. If successful, overwrite the original board's state with the solved copy's state
                            self.sudoku_matrix = Sudoku_Temp.sudoku_matrix
                            self.sudoku_preemptive = Sudoku_Temp.sudoku_preemptive
                            return True

                    # If all candidates for this cell fail, the puzzle is unsolvable from this state.
                    # Return False to backtrack to the previous guess.
                    return False

        return self.isSolved()

def same_row(riga1, colonna1, riga2, colonna2):
    if riga1 == riga2:
        return True
    else:
        return False

def same_column(riga1, colonna1, riga2, colonna2):
    if colonna1 == colonna2:
        return True
    else:
        return False

def same_block(r1, c1, r2, c2): # righe e colonne da 1 a 9
    same_row_block = (r1 - 1) // 3 == (r2 - 1) // 3
    same_col_block = (c1 - 1) // 3 == (c2 - 1) // 3

    return same_row_block and same_col_block

def same_block_different(r1, c1, r2, c2):
    return same_block(r1, c1, r2, c2) and (r1 != r2 or c1 != c2)


print("--- Sudoku Solver ---")
print("Enter the Sudoku as an 81-character string (read row by row).")
print("Use '0' or '.' for empty cells.")

sudoku_string = input("\nEnter Sudoku string: ").strip()

board = Sudoku(sudoku_string)
print("This is the sudoku you entered")
board.print()

board.reduce()
if board.isSolved():
    print("Sudoku solved by logical methods.")
    board.print()
    sys.exit(0)
board.last_algorithm()
if board.isSolved():
    print("Sudoku solved by brute-force.")
    board.print()
    sys.exit(0)
else:
    print("Sudoku not solved. Are you sure the input was right?")
    board.print()
    sys.exit(0)


# SOME SUDOKU
#
## TO SOLVE
#
# A = Sudoku("500009080000600097409020010000067953790000168650900724920030001800196030310200009")
# B = Sudoku("090000703040690010030001090000070531600040800000130000000500060009060105000809004")
#
#
## SOLVED
#
# A = Sudoku("150082000300070010000000753000527609000000500040063807400008000703040100008600300")
