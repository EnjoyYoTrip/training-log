import pickle,re,collections,zlib,base64,json,os
src=open('foods.py').read();exec(src[src.index('norm='):src.index('\n',src.index('norm='))])
rows,=pickle.load(open('/tmp/fd/rows.pkl','rb'))
# store brands sold only far from Louisiana
FAR=set(map(norm,"meijer|ahold|hyvee|hy-vee|wegmans|harris teeter|giant eagle|weis|shoprite|raley's|schnucks|tops|hannaford|first street|stater bros|big y|roundy's|spartan|western family|food club|signature select|signature|signature kitchens|safeway|giant|stop & shop|price chopper|pics|shaws|acme|king kullen|wakefern|bowl & basket|fareway|cub|wild oats|fresh & easy|smart & final|market pantry aus|lunds & byerlys|lowes foods|ingles|food lion|h-e-b|heb|hill country fare|central market|festival foods|market basket|save mart|sunny select|wylwood|csd|butera|woodman's|demoulas|brookshire's|pathmark|giant food|nob hill|bashas|dierbergs|marsh|martin's|shoppers|supervalu|piggly wiggly midwest|haggen|foodtown|key food|c-town|western beef|krasdale|gristedes|associated".split('|')))
bc=collections.Counter(norm(r[1]) for r in rows if r[0]=='grocery')
seen={};out=[]
for t,b,n,q,u,g,k,p,c,f,al in rows:
    nb=norm(b)
    if t=='grocery' and (nb in FAR or bc[nb]<4 or not nb):continue
    # drop the brand and repeated flavor text from the name
    n=re.sub(r'\s+',' ',n);bits=[x.strip() for x in n.split(',')];keep=[]
    for x in bits:
        if norm(x)==nb or any(set(norm(x).split())<=set(norm(y).split()) for y in keep):continue
        keep.append(x)
    n=', '.join(keep) or n
    if b and n.lower().startswith(b.lower()+' '):n=n[len(b)+1:]
    key=(nb,' '.join(sorted(set(norm(n).split())-set(nb.split()))))
    if key in seen:continue
    seen[key]=1;out.append((t,b.strip(),n,q,u,g,k,p,c,f,al))
print(len(out))
# short unit names
U={'grams':'g','gram':'g','tablespoon':'tbsp','tablespoons':'tbsp','teaspoon':'tsp','ounce':'oz','ounces':'oz','milliliter':'ml','fluid ounce':'fl oz','cups':'cup','pieces':'piece'}
z=lambda v:('%.1f'%v).rstrip('0').rstrip('.') if v<10 else str(round(v))
by=collections.defaultdict(list)
for t,b,n,q,u,g,k,p,c,f,al in out:
    u=U.get(u.lower(),u.lower());q=round(q,2)
    if u in('g','ml'):sv=''
    else:sv=f"{q:g} {u}"
    by[({'grocery':'g','everyday':'e','restaurant':'r','prepared':'p'}[t],b)].append('\t'.join([n,sv,z(g),str(round(k)),z(p),z(c),z(f)]+([al] if al else [])))
txt='\n'.join('#'+t+b+'\n'+'\n'.join(sorted(v)) for (t,b),v in sorted(by.items()))
co=zlib.compressobj(9,zlib.DEFLATED,31);d=co.compress(txt.encode())+co.flush()
print('text',len(txt)/1e6,'gz',len(d)/1e6)
open('/home/claude/training-log/foods.js','w').write('/* Food data from OpenNutrition (https://www.opennutrition.app), Open Database License 1.0. Includes data (c) Open Food Facts contributors. Trimmed; see CREDITS.md. */\nexport const count='+str(len(out))+';\nexport const data="'+base64.b64encode(d).decode()+'";\n')
print(os.path.getsize('/home/claude/training-log/foods.js')/1e6)
for w in('chipotle','raising cane','oikos','dymatize','nature valley','bens original','premier protein','great value','walk on','fairlife','celsius','chick fil a','whataburger','popeye','quest','optimum nutrition','ghost'):
    print(w,sum(1 for r in out if w in norm(r[1])),[r[2] for r in out if w in norm(r[1])][:3])
