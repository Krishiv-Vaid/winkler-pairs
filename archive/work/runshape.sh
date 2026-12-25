set -e
for n in "$@"; do
  ./shape $n 3 3 lib$n 3 > tr$n
  sort -k2,2n tr$n > data$n
  if (( n%3 != 1 ));then
    ./fast 100000 1 < data$n > v${n}a
    if [ -s v${n}a ];then python3 extract.py $n lib$n v${n}a|tail -1;fi
  fi
done
