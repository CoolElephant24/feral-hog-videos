#!/bin/bash
# bash finish.sh NAME : join seg/*.mp4 + mix.wav -> NAME-master.mp4 and NAME.mp4 (< 50 MB), then check frames
set -e
N=$1; ls seg/[0-9][0-9].mp4 | sed "s/^/file '/;s/$/'/" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy vid.mp4
ffmpeg -v error -y -i mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 48000 mixn.wav
ffmpeg -v error -y -i vid.mp4 -i mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $N-master.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $N-master.mp4)
if [ $(stat -c %s $N-master.mp4) -lt 48000000 ]; then cp $N-master.mp4 $N.mp4; else
 K=$(python3 -c "print(int(min(12000,46.5e6*8/$D/1000-200)))")
 ffmpeg -v error -y -i $N-master.mp4 -c:v libx264 -preset medium -b:v ${K}k -pass 1 -an -f null /dev/null
 ffmpeg -v error -y -i $N-master.mp4 -c:v libx264 -preset medium -b:v ${K}k -pass 2 -pix_fmt yuv420p -c:a copy -movflags +faststart $N.mp4; fi
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames:format=duration,size -of default=nw=1 $N.mp4
ffmpeg -hide_banner -i $N.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
python3 dup.py $N.mp4
