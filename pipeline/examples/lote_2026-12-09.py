import json,subprocess,sys
def e(em,label,bg,top=None,big=None,tag=None):
    d=dict(type="emoji",emoji=em,label=label,bg=bg)
    if big:d.update(badge_top=top,badge_big=big)
    if tag:d["tag"]=tag
    return d
R,B,G,P,O,T=[170,50,40],[30,80,180],[40,130,70],[110,50,160],[190,110,30],[20,120,130]
V={
"tarde_guerra-emus":dict(m="bombi",seed=808,hook="PERDIERON CONTRA|UNOS PÁJAROS",L=[
("Este ejército perdió una guerra contra pájaros.","ESTE EJÉRCITO/PERDIÓ UNA GUERRA/CONTRA PÁJAROS",dict(type="hero",emojis=["emu"],extras=['1f4a5', '1fa96'],bg=R)),
("Australia, mil novecientos treinta y dos: veinte mil emús invaden los cultivos.","AUSTRALIA, 1932:/20.000 EMÚS/INVADEN LOS CULTIVOS",dict(type="country",name="Australia",label="AUSTRALIA",badge_top="INVASIÓN DE",badge_big="20.000 EMÚS",span_start=90,span_end=60)),
("El gobierno manda soldados con dos ametralladoras y diez mil balas.","EL GOBIERNO MANDA/SOLDADOS CON/2 AMETRALLADORAS/Y 10.000 BALAS",e("1fa96","LOS SOLDADOS",G,"MUNICIÓN","10.000 BALAS")),
("Pero al atacar, los emús corren en todas direcciones.","PERO AL ATACAR/LOS EMÚS CORREN/EN TODAS DIRECCIONES",e("emu","¡A CORRER!",O,tag="INTENTO 1")),
("Les hacen una emboscada, y la ametralladora se traba.","LES HACEN/UNA EMBOSCADA/Y EL ARMA SE TRABA",e("1f527","ARMA TRABADA",B,tag="INTENTO 2")),
("Los persiguen en camiones, y uno termina chocando.","LOS PERSIGUEN/EN CAMIONES/Y UNO CHOCA",e("1f69a","CAMIÓN CHOCADO",P,tag="INTENTO 3")),
("El comandante dijo que aguantaban las balas como tanques.","EL COMANDANTE DIJO/QUE AGUANTABAN/COMO TANQUES",e("emu","EMÚ = TANQUE",T,"RESISTENCIA","DE TANQUE")),
("Al final, el ejército se retiró. Ganaron los emús.","AL FINAL/EL EJÉRCITO SE RETIRÓ/GANARON LOS EMÚS",e("1f3f3","EL EJÉRCITO SE VA",R,"GANADOR","LOS EMÚS")),
("¿Y hoy? Hay más de seiscientos mil. ¡Y están protegidos por ley!","¿Y HOY?/HAY MÁS DE 600.000/¡PROTEGIDOS POR LEY!",e("1f3c6","LOS CAMPEONES",O,"EMÚS HOY","+600.000")),
]),
"noche_caer-en-jupiter":dict(m="bit",seed=517,hook="JÚPITER NO|TIENE SUELO",L=[
("Si caes en Júpiter, nunca tocarás el suelo.","SI CAES EN JÚPITER/NUNCA TOCARÁS/EL SUELO",dict(type="hero",emojis=["jupiter"],extras=['1f9d1-200d-1f680'],bg=P)),
("Porque no tiene. Es una bola gigante de gas.","PORQUE NO TIENE/ES UNA BOLA/GIGANTE DE GAS",e("jupiter","JÚPITER",B,"SUELO SÓLIDO","NO EXISTE")),
("Primero cruzas nubes de amoníaco, con vientos de más de seiscientos kilómetros por hora.","PRIMERO CRUZAS/NUBES DE AMONÍACO/CON VIENTOS DE/+600 KM/H",e("1f32a","AMONÍACO",O,"VIENTOS","+600 KM/H")),
("A ciento cincuenta kilómetros, la presión ya es veintitrés veces la de la Tierra.","A 150 KILÓMETROS/LA PRESIÓN YA ES/23 VECES/LA DE LA TIERRA",e("1f5dc","TE APLASTA",R,"PRESIÓN","x23")),
("Por ahí se apagó la sonda Galileo. Aguantó cincuenta y ocho minutos.","POR AHÍ SE APAGÓ/LA SONDA GALILEO/AGUANTÓ 58 MINUTOS",e("1f6f0","SONDA GALILEO",T,"AGUANTÓ","58 MIN")),
("Tú sigues cayendo, y el gas se vuelve líquido poco a poco.","TÚ SIGUES CAYENDO/Y EL GAS/SE VUELVE LÍQUIDO",e("1f4a7","DE GAS A LÍQUIDO",B)),
("Más abajo hay un océano de hidrógeno convertido en metal.","MÁS ABAJO HAY/UN OCÉANO DE/HIDRÓGENO METÁLICO",e("1f30a","METAL LÍQUIDO",P,"OCÉANO DE","METAL")),
("¿Y el final? Nunca aterrizas. Te deshaces, y pasas a ser parte de Júpiter.","¿Y EL FINAL?/NUNCA ATERRIZAS/TE DESHACES/Y ERES PARTE DE JÚPITER",e("jupiter","AHORA ERES JÚPITER",R)),
]),
"5pm_camaron-pistola":dict(m="michi",seed=933,hook="MATA CON|UNA BURBUJA",L=[
("Este camarón mata con una burbuja.","ESTE CAMARÓN/MATA CON/UNA BURBUJA",dict(type="hero",emojis=["1f990"],extras=["1fae7"],bg=T)),
("Es el camarón pistola, y tiene una pinza gigante.","ES EL/CAMARÓN PISTOLA/Y TIENE UNA/PINZA GIGANTE",e("1f990","CAMARÓN PISTOLA",B)),
("La cierra tan rápido, que dispara un chorro de agua.","LA CIERRA/TAN RÁPIDO/QUE DISPARA/UN CHORRO DE AGUA",e("1f4a6","¡DISPARO!",P,tag="PASO 1")),
("Ese chorro forma una burbuja. Y cuando la burbuja colapsa, ¡pum!","ESE CHORRO/FORMA UNA BURBUJA/Y CUANDO COLAPSA/¡PUM!",e("1fae7","LA BURBUJA",G,tag="PASO 2")),
("La onda de choque aturde o mata a su presa.","LA ONDA DE CHOQUE/ATURDE O MATA/A SU PRESA",e("1f4a5","ONDA DE CHOQUE",R,tag="PASO 3")),
("Por un instante, adentro hay más de cuatro mil grados: casi como la superficie del Sol.","POR UN INSTANTE/HAY MÁS DE/4.000 GRADOS/CASI COMO EL SOL",e("2600","CASI COMO EL SOL",O,"ADENTRO","+4.000 °C")),
("¿Y lo más loco? En la Segunda Guerra Mundial, su ruido escondía submarinos enemigos.","¿Y LO MÁS LOCO?/EN LA SEGUNDA GUERRA/SU RUIDO ESCONDÍA/SUBMARINOS",e("1f50a","SU RUIDO",B,"CONFUNDÍA AL","SONAR")),
("Un camarón engañó a los ejércitos, sin darse cuenta.","UN CAMARÓN/ENGAÑÓ A EJÉRCITOS/SIN DARSE CUENTA",e("1f990","EL MÁS RUIDOSO",P)),
])}
k=sys.argv[1];v=V[k];L=v["L"]+[("Sígueme para más datos curiosos.","SÍGUEME",dict(type="cta"))]
json.dump({"es":{"lines":[a for a,_,_ in L]}},open("out/spec.json","w"))
json.dump(dict(handle="@DatoCuriosoAlDia",hook_text=v["hook"],mascot=v["m"],caps=[b.split("/") if "KM/H" not in b else ["PRIMERO CRUZAS","NUBES DE AMONÍACO","CON VIENTOS DE","+600 KM/H"] for _,b,_ in L],scenes=[c for *_,c in L]),open("out/render_es.json","w"))
run=lambda *a:subprocess.run(["python3",*a],check=True)
run("pipeline/tts.py","out/spec.json")
D=sum(json.load(open("out/durs_es.json")));print(k,"voz",round(D,1),flush=True)
if D>40.3: sys.exit("LARGO")
run("pipeline/music.py",str(int(D)+5),"out/music.wav",str(v["seed"]))
o=f"videos/2026-12-09_{k}_es.mp4"
run("pipeline/top5.py","out/render_es.json","out/voice_es.wav","out/durs_es.json","out/music.wav",o)
s=json.load(open("out/durs_es.json"));t=0;ts=[0]
for x in s: ts.append(t+x*.75);t+=x
for i,x in enumerate(ts): subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(x),"-i",o,"-frames:v","1","-vf","scale=300:-1",f"out/f_{i:02}.png"],check=True)
subprocess.run(f"rm -f out/sheet_{k}.png; ffmpeg -loglevel error -y -i out/f_%02d.png -frames:v 1 -vf tile=6x2 out/sheet_{k}.png; rm out/f_*.png",shell=True)
