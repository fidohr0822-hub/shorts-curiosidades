# hoja.sh escenas.js words.json t1,t2,... salida.png : hoja de fotogramas para revisar (con el servidor local en marcha)
F=../../out/st_$(basename $1 .js)_$$; rm -rf $F; node render.js $1 $2 $F $3 && ffmpeg -v error -y -i $F/%05d.jpg -vf scale=380:-1,tile=5x2 -frames:v 1 $4; rm -rf $F
