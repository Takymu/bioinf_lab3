#!/bin/bash
FLAGSTAT_FILE="flagstat.txt"

MAPPED_PERC=$(grep "mapped (" $FLAGSTAT_FILE | head -n 1 | awk -F'(' '{print $2}' | awk -F'%' '{print $1}')

echo "Процент картирования: $MAPPED_PERC%"

IS_GOOD=$(echo "$MAPPED_PERC >= 5.0" | bc)

if [ "$IS_GOOD" -eq 1 ]; then
    echo "OK"
    echo "OK" > result.txt
else
    echo "not OK..."
    echo "not OK..." > result.txt
fi