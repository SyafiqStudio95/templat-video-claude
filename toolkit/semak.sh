#!/usr/bin/env bash
# Semak persediaan. Tidak mengubah apa-apa.   toolkit/semak.sh
ok=0
ada(){ if eval "$2" >/dev/null 2>&1; then echo "SEDIA   $1"; else echo "BELUM   $1   -> $3"; ok=1; fi; }
ada "hyperframes (grafik dan render)" "command -v hyperframes" "npm install -g hyperframes@0.9.96"
ada "ffmpeg (potong video)" "command -v ffmpeg && command -v ffprobe" "apt-get install -y ffmpeg"
ada "faster-whisper (suara kepada teks)" "python3 -c 'import faster_whisper, numpy'" "pip install faster-whisper"
# sampai = pelayan menjawab; 403 daripada proksi dikira disekat
for h in drive.google.com drive.usercontent.google.com docs.google.com huggingface.co fonts.googleapis.com; do
  ada "laman $h" "curl -sS -o /dev/null -m 20 https://$h/" "tambah $h pada Allowed domains environment"
done
exit $ok
