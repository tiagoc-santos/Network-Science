#!/usr/bin/env zsh

runFolder=${1:-"runs"}

for N in {'20-30','70-80'}; do
    for E in {0,1,4,15,100}; do
        echo N=$N E=$E
        python graph.py N"$N"E"$E".png "NatShare $N E=$E" $runFolder/*/*N${~:-<$N>}E${~:-$E}df*.csv &
    done;
done

wait $(jobs -p)
