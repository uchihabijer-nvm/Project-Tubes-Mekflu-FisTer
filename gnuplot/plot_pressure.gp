
set terminal pngcairo size 1200,800
set output "../plots/dynamic_pressure.png"

set title "Wind Velocity vs Dynamic Pressure"
set xlabel "Wind Velocity (m/s)"
set ylabel "Dynamic Pressure (Pa)"

set grid
set datafile separator ","


plot "../data/dynamic_pressure.csv" using 1:2 every ::1 \
with linespoints linewidth 2 pointtype 7 \
title "Dynamic Pressure"

set output "C:/Users/LENOVO/OneDrive/Desktop/PAPER_PAYUNG/plots/dynamic_pressure.png"
