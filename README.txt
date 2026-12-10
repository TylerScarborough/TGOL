Welcome to Thonny's Game of Life!


TGOF is a cell cycle simulator built for the Thonny editor based on Conway's game of life.
It follows the three rules of Conway's game of life
 - If a cell is alive and it has less than 2 or more than three neighbors, it dies on the next generation
 - If a cell is alive and it has 2 or 3 neighbors, it survives to the next generation 
 - If a cell is dead and it has three neighbors, it lives on the next generation
The program will then display the subsequent generation based on user input. See how long your population can survive,
or test out famous formations with 100% accuracy.

Thank you to John Conway for coming up with the rules for his cell simulator.

To start, create a .csv file with a rows and columns filled with 0's and 1's. The file doesn't have to be a square, 
but it should look something like this...

0,0,0,0,0
0,0,1,0,0
0,0,1,0,0
0,0,1,0,0
0,0,0,0,0

The program will yell at you if you do not format your file the intended way. If you are for 
some reason experiencing issues, copy a provided program and try altering the cells to your liking.
After you finish creating your population, the program will ask if you want to see the rules,
and then you are welcome to submit your file to the simulator. Please write the name + .csv
to start the program. 

Additionally, the program will fail if you do not give your population enough empty space to grow.
Try to give your cells lots of open Zeros to flourish in.

Once you submit the file, the program will begin. A matplotlib scatterplot will appear displaying the 
results of the subsequent generation, and you can choose to move to the next one as many times
as you like.

This program requires you to have Matplotlib and a CSV reader installed

This program also needs to be placed inside a folder with the rest of the .csv files, along with
a blank .csv file called result.csv (IMPORTANT! If this file is not present the program will not work)

Please also note that you cannot save the results of your generations to a file, mostly
because a lot of them end in death. Feel free to write down any formation that you find interesting 
in the middle of the simulation

Once set up, have fun! Feel free to create your own populations, recreate formations, or just
experiment with the simulator. There's no correct way to live after all!


Author - Tyler Scarborough (Tylerscarborough543@gmail.com)



