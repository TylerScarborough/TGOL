"""
Tyler Scarborough
CS1210
Final Project
"""

import csv
import matplotlib.pyplot as plt

def check_important(csv):
    pass

def neighbors(file, x, y):
    with open(file, newline='') as csvfile:
        reader = csv.reader(csvfile)
        neigh_num = 0
        data = list(reader)
        for xcoord in range (-1,2,1):
            for ycoord in range (-1,2,1):
                if xcoord == 0 and ycoord == 0:
                    pass
                else:
                    try:
                        if data[ycoord + y][xcoord + x] == '1':
                            neigh_num += 1
                    except IndexError:
                        pass
        return neigh_num
        
def cell_update_state(file, c_state, x, y):
    neighbor_num = neighbors(file, x, y)
    if neighbor_num <= 1 or neighbor_num >= 4:
        return "dead"
    elif (neighbor_num >= 2 or neighbor_num == 3) and c_state == "alive":
        return "alive"
    elif neighbor_num == 3:
        return "alive"
    else:
        return "dead"

if __name__ == "__main__":
    first = True
    cont = True
    generation = 0
    print('Welcome to Thonnys Game of Life! \n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n'
        'In order for this program to work, please create a csv file containing Ones and Zeros '
        'in various cells. \nThis program will simulate life based on your "Alive" and "Dead" cells. '
        '\nI have provided some examples for you too use as well. \nOnce you have your file, submit the name + '
        '.csv. Make sure they are in the same folder!')
    if str(input('\nWould you like to see the rules to the game? (y or n): ')).lower() == 'y':
        print('\nEach "Alive" cell will live, die, or reproduce based on these rules\n'
              ' - If an alive cell has less than 2 or more than 3 neighbors, it will die\n'
              ' - If an alive cell has 2 or 3 neighbors, it will live\n'
              ' - If a dead cell has exactly 3 neighbors, it will be born\n'
              'Use these rules to create a population that will last forever, or make a random population and see how long it lasts')
    while cont:   
        alive = {}
        if first:
            not_ready = True
            while not_ready:
                not_ready = False
                cfile = str(input("What file would you like to start with: "))
                with open(cfile, newline='') as csvfile:
                    reader = csv.reader(csvfile)
                    for row in reader:
                        for i in range(len(row)):
                            if (row[i] != '1' and row[i] != '0'):
                                print('Sorry! Your file is formatted incorrectly. Please only'
                                ' input Zeros and Ones into a square seprated by Commas to create a grid for this program')
                                not_ready = True
                                break
                        if not_ready:
                            break
        else:
            cfile = 'result.csv'
        with open(cfile, newline='') as csvfile:
            reader = csv.reader(csvfile)
            row_num = 0
            for row in reader:
                for i in range(len(row)):
                    if row[i] == '1':
                        alive[(i, row_num)] = [i, row_num, "alive"]
                row_num += 1
        first = False
        interest = {}
        for i in alive:
            for xcoord in range(-1,2,1):
                for ycoord in range(-1,2,1):
                    interest[(xcoord + i[0]), (ycoord + i[1])] = [(xcoord + i[0]), (ycoord + i[1]), '']
                    if ((xcoord + i[0]), (ycoord + i[1])) in alive and ((xcoord + i[0]), (ycoord + i[1])) in interest:
                        interest[((xcoord + i[0]), (ycoord + i[1]))][2] = "alive"
                    else:
                        interest[((xcoord + i[0]), (ycoord + i[1]))][2] = "dead"
        for i in interest:
            interest[i][2] = cell_update_state(cfile, interest[i][2], interest[i][0], interest[i][1])
        x = [-5,15]
        y = [5,-15]
        for i in interest:
            if interest[i][2] == 'alive':
                x.append(interest[i][0])
                y.append(-1 * interest[i][1])
        generation += 1
        plt.scatter(x,y)
        plt.title(f'Generation {generation}')
        plt.grid(True)
        plt.show(block=False)
        plt.pause(0.3)
        alive.clear()
        for i in interest:
            if interest[i][2] == 'alive':
                alive[(interest[i][0], interest[i][1])] = [interest[i][0], interest[i][1], interest[i][2]]    
        with open('result.csv', 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            row_line = []
            for x in range(0,100,1):
                for y in range(0,100,1):
                    try:
                        if (y,x) in alive:
                            row_line.append('1')
                        else:
                            row_line.append('0')
                    except KeyError:
                        row_line.append('0')
                writer.writerow(row_line)
                row_line.clear()
        if str(input("Would you like to continue? (y or n): ")).lower() == 'n':
            cont = False
        plt.close()
            #CODE WORKS
            

        
        
        
    
       
    
