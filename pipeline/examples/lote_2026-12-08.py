import json,subprocess,sys
E=lambda e,l,bg,tag=None,bt=None,bb=None:{k:v for k,v in dict(type="emoji",emoji=e,label=l,bg=bg,tag=tag,badge_top=bt,badge_big=bb).items() if v}
P,B,G,R,T,O=[110,50,170],[30,90,200],[30,130,80],[180,40,50],[20,120,130],[190,100,20]
cta=("Sígueme para más datos curiosos.",{"type":"cta"})
V={
"2026-12-08_tarde_cosquillas":("bombi","NO PUEDES|HACERTE COSQUILLAS",41,[
("No puedes hacerte cosquillas. Inténtalo.",{"type":"hero","emojis":["1f923","1f590"],"bg":P}),
("Si te las hace otro, te retuerces de risa.",E("1f602","OTRA PERSONA",O)),
("Pero con tus propias manos, nada.",E("1f610","TÚ MISMO",B,None,"COSQUILLAS","CERO")),
("La culpa es de tu cerebelo.",E("1f9e0","CEREBELO",P,"EL CULPABLE")),
("Cada vez que te mueves, predice lo que vas a sentir.",E("1f52e","PREDICE",T)),
("Y como ya lo sabe, le baja el volumen a esa sensación.",E("1f507","BAJA EL VOLUMEN",R)),
("Pero unos científicos lograron engañarlo con robots.",E("1f916","EL EXPERIMENTO",B)),
("Hicieron que el toque llegara con un pequeño retraso.",E("23f3","UN RETRASO",G)),
("Y las cosquillas volvieron.",E("1f923","¡VOLVIERON!",O)),
("O sea: tu cerebro te arruina la broma antes de que empiece.",E("1f9e0","AGUAFIESTAS",P)),cta]),
"2026-12-08_5pm_popo-cubo":("michi","ESTE ANIMAL HACE|POPÓ CUADRADA",52,[
("Este animal hace popó cuadrada.",{"type":"hero","emojis":["1f4a9","1f4e6"],"bg":T}),
("Es el wombat, de Australia. Hace hasta cien cubos al día.",{"type":"country","name":"Australia","label":"WOMBAT","badge_top":"HASTA","badge_big":"100 CUBOS AL DÍA","span_start":100,"span_end":50}),
("Y no, su trasero no es cuadrado.",E("1f6ab","NO ES POR ESO",B)),
("El secreto es su intestino: mide diez metros.",E("1f4cf","SU INTESTINO",G,None,"MIDE","10 METROS")),
("Tiene partes rígidas y partes elásticas, que aprietan a distinta velocidad.",E("1faa2","RÍGIDO + ELÁSTICO",P)),
("Tras cuarenta mil contracciones, aparecen las esquinas.",E("1f4e6","¡UN CUBO!",O,None,"CONTRACCIONES","40.000")),
("¿Para qué? Se sospecha que para que no ruede al marcar territorio.",E("1faa8","QUE NO RUEDE",G)),
("Y los que lo descubrieron ganaron un premio: el Ig Nobel.",E("1f3c6","IG NOBEL 2019",R)),cta]),
"2026-12-08_noche_saliva-hirvio":("bit","SINTIÓ HERVIR|SU SALIVA",63,[
("Este hombre sintió hervir su saliva.",{"type":"hero","emojis":["1f468-200d-1f680","1f445"],"bg":R}),
("En mil novecientos sesenta y seis, Yim Leblán probaba un traje de la Nasa.",E("1f468-200d-1f680","JIM LEBLANC",B,None,"NASA","1966")),
("Estaba en una cámara sin aire, casi como en el espacio.",E("1f30c","SIN AIRE",P)),
("De pronto, el traje perdió presión.",E("1f6a8","¡FALLA!",R)),
("Sin presión, los líquidos hierven solo con el calor de tu cuerpo.",E("1f321","HIERVE A 37 °C",O)),
("Lo último que sintió fue su lengua burbujeando. Y se desmayó.",E("1f445","BURBUJAS",T)),
("¿Explotó como en las películas? No. La piel aguanta.",E("1f4a5","EXPLOTAR = MITO",P)),
("Le devolvieron el aire justo a tiempo.",E("1f4a8","AIRE",G)),
("Despertó, y se fue a almorzar a su casa.",E("1f35d","A ALMORZAR",O)),cta]),
}
fix={"cien":"100","diez metros":"10 metros","cuarenta mil":"40.000","mil novecientos sesenta y seis":"1966","Yim Leblán":"Jim LeBlanc","Nasa":"NASA"}
for slug,(m,h,seed,L) in V.items():
    if len(sys.argv)>1 and sys.argv[1] not in slug: continue
    json.dump({"es":{"lines":[l for l,_ in L]}},open("out/spec.json","w"))
    subprocess.run(["python3","pipeline/tts.py","out/spec.json"],check=True)
    d=sum(json.load(open("out/durs_es.json"))); print(slug,round(d,1),flush=True)
    caps=[]
    for l,_ in L:
        for a,b in fix.items(): l=l.replace(a,b)
        w=l.upper().split();ch=[];cur=""
        for x in w:
            if cur and len(cur)+1+len(x)>17: ch.append(cur);cur=x
            else: cur=(cur+" "+x).strip()
        caps.append(ch+[cur])
    json.dump({"handle":"@DatoCuriosoAlDia","hook_text":h,"mascot":m,"caps":caps,"scenes":[s for _,s in L]},open("out/r.json","w"))
    subprocess.run(["python3","pipeline/music.py",str(int(d+5)),"out/music.wav",str(seed)],check=True)
    o=f"videos/{slug}_es.mp4"
    subprocess.run(["python3","pipeline/top5.py","out/r.json","out/voice_es.wav","out/durs_es.json","out/music.wav",o],check=True)
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",o,"-vf","fps=1/%.2f,scale=270:-1,tile=5x2"%(d/10),"-frames:v","1",f"out/{slug}.png"])
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",o,"-vf","scale=270:-1","-frames:v","1",f"out/{slug}_0.png"])
