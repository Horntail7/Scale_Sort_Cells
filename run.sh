#!/bin/bash

dir=`pwd`
samples=/data/Persist/ScaleBio/AWS/Analysis_From_Scale/samples

if [ ! -d $samples ]
then
    echo "samples directory missing"
    echo "edit samples varible in the script"
    exit
fi


if [ ! -d $dir/work ]
then
    mkdir $dir/work
fi

for tp in `ls $samples | grep Timepoint | grep matrix`
do

    if [ ! -d $dir/work/$tp ]
    then
	mkdir $dir/work/$tp
    fi

    cd $dir/work/$tp

    infol=$samples/$tp.filtered.matrix
    incsv=$samples/$tp.allCells.csv

    python3 $dir/sort_cells.py --loc $infol --ids $incsv

    cd $dir
done
