set -e
./offline/build.sh > ../work/typeset/buildlog 2>&1 || { tail -32 ../work/typeset/buildlog; exit 1; }
grep -Ei "overfull|underfull|missing character|warning: main.tex" ../work/typeset/buildlog|head -40
pdfinfo winkler-pairs.pdf|head -17
