import json,struct,numpy as np
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}
NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def load(p='/tmp/an/ecorche/model/ecorche.glb'):
    b=open(p,'rb').read();n=struct.unpack_from('<I',b,12)[0];j=json.loads(b[20:20+n]);bn=b[28+n:]
    def acc(i):
        a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];t=np.dtype(CT[a['componentType']]);c=NC[a['type']]
        o=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride') or t.itemsize*c
        raw=np.frombuffer(bn,np.uint8,count=st*(a['count']-1)+t.itemsize*c,offset=o)
        r=np.lib.stride_tricks.as_strided(raw,(a['count'],t.itemsize*c),(st,1)).copy()
        return r.view(t).reshape(a['count'],c)
    out={}
    for nd in j['nodes']:
        if 'mesh' not in nd: continue
        e=nd.get('extras',{});pr=j['meshes'][nd['mesh']]['primitives'][0];at=pr['attributes']
        T=np.array(nd.get('translation',[0,0,0]),float);S=np.array(nd.get('scale',[1,1,1]),float)
        v=(acc(at['POSITION'])*S+T)*1e-4
        f=acc(pr['indices']).reshape(-1,3).astype(int)
        c=acc(at['COLOR_0']) if 'COLOR_0' in at else None
        out[e.get('name',nd['name'])]=dict(v=v,f=f,c=c,**{k:e.get(k) for k in('layer','side')})
    return out
