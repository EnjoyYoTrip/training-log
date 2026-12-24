import csv,json,re,collections,gzip,base64,sys
csv.field_size_limit(10**9)
norm=lambda s:' '.join(w[:-1] if len(w)>3 and w.endswith('s') and not w.endswith('ss') else w for w in re.sub(r"[^a-z0-9% ]+",' ',s.lower().replace("'",'').replace('’','').replace('&',' ')).split())
rows=[];bad=0
for x in csv.DictReader(open('/tmp/fd/on/opennutrition_foods.tsv',encoding='utf8'),delimiter='\t'):
    try:
        n=json.loads(x['nutrition_100g'] or '{}');s=json.loads(x['serving'] or '{}');g=float(s['metric']['quantity']);k,p,c,f=[float(n.get(a) or 0) for a in('calories','protein','carbohydrates','total_fat')]
    except Exception:bad+=1;continue
    if not 1<=g<=1500 or k>905 or p>101 or c>101 or f>101:bad+=1;continue
    est=4*p+4*c+9*f;alc=float(n.get('alcohol') or 0)*7
    if alc==0 and abs(est-k)>max(45,.35*max(est,k)):bad+=1;continue
    nm=x['name'].strip();b=''
    if ' by ' in nm and x['type']!='everyday':nm,b=nm.rsplit(' by ',1)
    if not re.search('[a-z]',nm.lower()) or len(nm)>90 or not nm.isascii() and x['type']=='grocery' and not re.match(r"^[\x00-\x7fàâäéèêëîïôöûüçñ’–—™®½¼¾]*$",nm,re.I):bad+=1;continue
    u=s.get('common') or {};q=u.get('quantity') or 1;un=(u.get('unit') or 'serving')
    rows.append((x['type'],b,nm,q,un,g,k*g/100,p*g/100,c*g/100,f*g/100,'|'.join(a for a in json.loads(x['alternate_names'] or '[]')[:8] if '|' not in a and '\t' not in a) if x['type']=='everyday' else ''))
print(len(rows),'ok',bad,'bad')
bc=collections.Counter(norm(r[1]) for r in rows if r[0]=='grocery');print(len(bc),'brands');print([ (t,sum(v for v in bc.values() if v>=t)) for t in(5,10,20,40,80)]);print(bc.most_common(60))
import pickle;pickle.dump((rows,),open('/tmp/fd/rows.pkl','wb'))
