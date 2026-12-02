"""Lista de palabras que no se muestran ni se aceptan en el juego de palabras de Re Patente!.
Criterio: groserías, palabras sexuales vulgares, insultos y términos discriminatorios, con foco en el uso argentino.
También palabras de actos sexuales, pornografía, prostitución y abuso, y genitales.
Se dejan las palabras de identidad y orientación (homosexual, lesbiana, travesti), sexo/sexual (también significan género) y las que en Argentina
tienen un uso común no ofensivo (negro, cola, paja, polla, pito, mariquita, cojo, forro, chocho)."""

# Sustantivos y adjetivos: se bloquean con plural, femenino/masculino, diminutivo y aumentativo.
NOMBRES = """
pija verga poronga garompa chota choto concha conchudo coño culo ojete orto teta tetona
pajero mamada pete petero garche puta puto putita putazo putero ramera trolo trola trolazo marica maricon
tortillera bollera porno culiado culeado sorete mierda mierdero cagon cagada cagadero
boludo boludez pelotudo pelotudez gil gilada gilipollas idiota imbecil estupido estupidez tarado
mogolico mongolico subnormal cretino hijueputa malparido cabron carajo pendejo villero negrada groncho
sudaca chupapija chupaculo lameculo soplapollas follador garchador cogedor pajera
"""
# Verbos: se bloquean sus conjugaciones más comunes (no por prefijo, para no tocar palabras como "culebra" o "cognitivo").
VERBOS_AR = "follar garchar culear cagar pajear joder_x chingar putear boludear pelotudear"  # joder es -er, va abajo
VERBOS_ER = "coger joder"

def _fold(s):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '#')) if unicodedata.category(c) != 'Mn').replace('#', 'ñ').upper()

def variantes_nombre(w):
    w = _fold(w); out = {w}
    base = w[:-1] if w[-1] in 'AO' else w
    for suf in ['O', 'A', 'OS', 'AS', 'ITO', 'ITA', 'ITOS', 'ITAS', 'AZO', 'AZA', 'AZOS', 'AZAS', 'ON', 'ONA', 'ONES', 'ONAS', 'UDO', 'UDA', 'UDOS', 'UDAS']:
        out.add(base + suf)
    out.add(w + 'S'); out.add(w + 'ES')
    return out

AR = ['AR','O','AS','A','AMOS','AN','E','ES','EN','EMOS','EIS','E','ASTE','O','ARON','ABA','ABAS','ABAMOS','ABAN','ANDO','ADO','ADA','ADOS','ADAS',
      'ARE','ARAS','ARA','ARAN','ARIA','ARIAS','ARIAN','ARA','ARAS','ARAN','ASE','ASEN','ARSE','ARTE','ARLO','ARLA','ARLOS','ARLAS','ARME','ATE','ALO','ALA',
      'ANDOLO','ANDOLA','ANDOTE','ADOR','ADORA','ADORES','ADORAS','ADA','ADAS','ON','ONA','ONES']
ER = ['ER','O','ES','E','EMOS','EN','I','ISTE','IO','IMOS','IERON','IA','IAS','IAMOS','IAN','IENDO','IDO','IDA','IDOS','IDAS','ERE','ERAS','ERA','ERAN',
      'ERIA','ERIAS','ERIAN','IERA','IERAS','IERAN','IESE','ERSE','ERTE','ERLO','ERLA','ERLOS','ERLAS','ERME','ETE','EDOR','EDORA','EDORES']

def variantes_verbo(inf, ends):
    inf = _fold(inf.split('_')[0]); stem = inf[:-2]
    out = {stem + e for e in ends}
    if inf == 'COGER':  # "cojo/coja" también significan rengo/renga: no se bloquean
        out |= {stem + e for e in ['ER', 'ES', 'E', 'EN', 'EMOS']}
    return out

# Palabras que se bloquean tal cual, sin variantes (cortas o con otros significados al agregar letras).
EXACTAS = """trava travas culero culera culeros culeras cojones cojonudo cojonuda boludeces pelotudeces gilipolleces idioteces idiotez
pendejada pendejadas sexy sexys orgasmo orgasmos masturbacion masturbar masturbarse erecciones ereccion eyacular eyaculacion
pornografia pornografico pornografica pornograficos pornograficas prostituta prostitutas prostituto prostitutos prostitucion
pedofilia pedofilo pedofilos pedofila violador violadores violadora pene penes vagina vaginas vaginal"""
# Palabras comunes que no se bloquean aunque las genere alguna variante.
PERMITIDAS = "traves paraguas bolita bolitas cornudo cornudos chocho chocha chochos chochas pijo pijos folllon follon follones teto troles trol verges forres puts culas concho conchos gila"

def bloqueadas():
    s = set(_fold(w) for w in EXACTAS.split())
    for w in NOMBRES.split(): s |= variantes_nombre(w)
    for v in VERBOS_AR.split():
        if v.endswith('_x'): continue
        s |= variantes_verbo(v, AR)
    for v in VERBOS_ER.split(): s |= variantes_verbo(v, ER)
    return s - {_fold(w) for w in PERMITIDAS.split()}

if __name__ == '__main__':
    b = bloqueadas(); print(len(b))
