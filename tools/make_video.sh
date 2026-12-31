#!/bin/bash
# Живой осьминог и заставка логотипа: прозрачное видео 24 к/с вместо анимированного WebP (12 к/с, 4,3 МБ, рывки).
#   bash tools/make_video.sh        # пишет assets/video/*.webm (Chrome, Firefox, Android) и *.mov (HEVC с альфой: Safari, iPhone)
# Кадры: 07_OctoTechnology_Logo/final/{octo-wave,octo-swim-calm,logo-anim-swim}. Нужен Mac (hevc_videotoolbox) и ffmpeg.
# Рамка осьминога 882x920+30+51 общая для всех 240 кадров; рамка логотипа совпадает с assets/logo-still.webp.
set -e
cd "$(dirname "$0")/.."
F=../../07_OctoTechnology_Logo/final
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
mkdir -p assets/video "$T/o"
i=0; for f in "$F"/octo-wave/frame_*.png "$F"/octo-swim-calm/frame_*.png; do ln -s "$(cd "$(dirname "$f")" && pwd)/$(basename "$f")" "$T/o/$(printf %03d $i).png"; i=$((i+1)); done
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
OCTO="crop=882:920:30:51"; LOGO="pad=1280:740:0:0:color=black@0,crop=1250:730:5:3"
vp9() { ffmpeg -v error -y -framerate 24 -i "$1" -vf "$2,scale=$3:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuva420p" -c:v libvpx-vp9 $C -crf $4 -b:v 0 -row-mt 1 -threads 2 -cpu-used 4 -auto-alt-ref 0 "$5"; }
hevc() { ffmpeg -v error -y -framerate 24 -i "$1" -vf "$2,scale=$3:flags=lanczos,format=bgra" -c:v hevc_videotoolbox $C -allow_sw 1 -alpha_quality 0.6 -b:v $4 -tag:v hvc1 -movflags +faststart "$5"; }
vp9 "$T/o/%03d.png" "$OCTO" 720:752 35 assets/video/octo.webm &
vp9 "$F/logo-anim-swim/frame_%03d.png" "$LOGO" 1000:584 32 assets/video/logo.webm &
hevc "$T/o/%03d.png" "$OCTO" 640:668 600k assets/video/octo.mov &
hevc "$F/logo-anim-swim/frame_%03d.png" "$LOGO" 880:514 700k assets/video/logo.mov &
wait
ls -la assets/video
