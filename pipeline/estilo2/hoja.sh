# hoja.sh t1,t2,... salida.png : hoja de fotogramas para revisar
F=../../out/st; rm -rf $F; time node render.js colibri.js ../../out/words.json $F $1 && ffmpeg -v error -y -i $F/%05d.jpg -vf scale=380:-1,tile=5x2 -frames:v 1 $2
