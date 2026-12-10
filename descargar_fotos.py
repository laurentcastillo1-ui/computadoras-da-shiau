"""Opcional: descarga las fotos de referencia desde una conexión a Internet propia.
No requiere paquetes externos. Usar únicamente imágenes con permiso de uso.
"""
import json, re, urllib.request, pathlib
root=pathlib.Path(__file__).resolve().parent
file=root/'js/catalogo.js'
text=file.read_text(encoding='utf-8')
marker='const INITIAL_PRODUCTS = '
start=text.index(marker)+len(marker)
items=json.loads(text[start:].strip().rstrip(';'))
sources={x['producto']:x['fotografia'] for x in json.loads((root/'imagenes/fuentes.json').read_text(encoding='utf-8'))}
for p in items:
    if not p.get('photo'): continue
    url=sources[p['name']]
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req,timeout=12) as r:
            b=r.read(8_000_001)
        if len(b)>8_000_000: raise ValueError('imagen demasiado grande')
        ext='jpg' if b.startswith(b'\xff\xd8\xff') else 'png' if b.startswith(b'\x89PNG\r\n\x1a\n') else 'gif' if b.startswith((b'GIF87a',b'GIF89a')) else 'webp' if b[:4]==b'RIFF' and b[8:12]==b'WEBP' else None
        if not ext:raise ValueError('respuesta no es una imagen compatible')
        path=root/'imagenes'/f'{p["id"]}.{ext}'
        path.write_bytes(b);p['image']='imagenes/'+path.name;p['photo']='';print('OK:',p['name'])
    except Exception as e:print('No disponible:',p['name'],e)
file.write_text(text[:start]+json.dumps(items,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
print('Terminado. Si ya usaste la tienda, abre un navegador nuevo o borra los datos locales del sitio.')
