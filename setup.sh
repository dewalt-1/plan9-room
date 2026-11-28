#!/bin/sh
# Splits a 9front 386 CD image into 1 MB parts, each compressed with zstd,
# the way v86 loads them (images/9front/<start>-<end>.iso.zst).
#
#   sh setup.sh 9front-11952.386.iso
#
# Needs zstd. Then open index.html?setup to make a new saved state (see README).
set -e
iso="$1"
[ -f "$iso" ] || { echo "usage: sh setup.sh 9front-XXXXX.386.iso"; exit 1; }
chunk=1048576
size=$(wc -c < "$iso" | tr -d ' ')
rm -rf images/9front
mkdir -p images/9front
tmp=$(mktemp -d)
split -b $chunk -a 4 "$iso" "$tmp/part."
start=0
for part in "$tmp"/part.*; do
    end=$((start + chunk))
    # the last part is filled up to 1 MB with zeros
    dd if=/dev/zero bs=1 count=$((chunk - $(wc -c < "$part"))) 2>/dev/null >> "$part"
    zstd -q -19 "$part" -o "images/9front/$start-$end.iso.zst"
    start=$end
done
rm -rf "$tmp"
sed -i.bak "s/size: [0-9]*,.*$/size: $size, \/\/ set by setup.sh/" index.html && rm index.html.bak
echo "$(ls images/9front | wc -l | tr -d ' ') parts, $(du -sh images/9front | cut -f1), image size $size"
