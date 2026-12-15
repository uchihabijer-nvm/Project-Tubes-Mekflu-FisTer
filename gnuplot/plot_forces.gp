
set terminal pngcairo size 1200,800
set output "C:/Users/LENOVO/OneDrive/Desktop/PAPER_PAYUNG/plots/aerodynamic_forces.png"

set title "Wind Velocity vs Aerodynamic Forces"
set xlabel "Wind Velocity (m/s)"
set ylabel "Aerodynamic Force (N)"

set grid
set key top left
set datafile separator ","

plot "C:/Users/LENOVO/OneDrive/Desktop/PAPER_PAYUNG/data/aerodynamic_forces.csv" using 1:2 every ::1 with linespoints linewidth 2 pointtype 7 title "Drag Force", \
     "" using 1:3 every ::1 with linespoints linewidth 2 pointtype 5 title "Lift Force", \
     "" using 1:4 every ::1 with linespoints linewidth 2 pointtype 9 title "Resultant Force"

set output
