from pathlib import Path
import numpy as np, csv, json, shutil, zipfile, html, base64, hashlib
from PIL import Image, ImageDraw, ImageFont
p=Path('/mnt/data'); old=p/'Camera-lineweight'; d=p/'Camera-lineweight-v2'; shutil.copytree(old,d,dirs_exist_ok=True)
res=[720,1080,1440,2160]; shots=['远景','全景','中景','近景','特写']; gaps=[.75,1.5,3,6,12]; widths=[.5,1,2,4,8]; phases=[0,.25,.5,.75]
def sample(g,w,phase):
    # exact area coverage in each pixel; two parallel black stripes, center spacing g
    intervals=sorted([(phase-g/2-w/2,phase-g/2+w/2),(phase+g/2-w/2,phase+g/2+w/2)])
    if intervals[1][0]<=intervals[0][1]: intervals=[(intervals[0][0],max(intervals[0][1],intervals[1][1]))]
    x=np.arange(-48,49); a=np.zeros(len(x))
    for lo,hi in intervals:a+=np.maximum(0,np.minimum(x+.5,hi)-np.maximum(x-.5,lo))
    a=np.clip(a,0,1); l=np.where(x<phase)[0]; r=np.where(x>=phase)[0]; i=l[np.argmax(a[l])]; j=r[np.argmax(a[r])]; peak=min(a[i],a[j]); valley=min(a[i+1:j]) if j-i>1 else 1
    return a,bool(peak>=.5 and peak-valley>=.25)
rows=[]
for role,factor in [('A',1),('B',.8)]:
 for h in res:
  for s,g in zip(shots,gaps):
   for w in widths:
    for mode in ['固定像素','按分辨率缩放']:
     actual=w*(h/1080 if mode=='按分辨率缩放' else 1); gap=g*factor*h/1080
     n=sum(sample(gap,actual,ph)[1] for ph in phases)
     rows.append([role,h,s,gap,w,mode,actual,n,n==4])
with open(d/'06-交叉实验.csv','w',newline='',encoding='utf-8-sig') as f:
 wr=csv.writer(f);wr.writerow(['合成样本','高度px','景别标签','线中心间距px','基准线宽px','线宽模式','实际线宽px','通过相位数','四相位全通过']);wr.writerows(rows)
def subset(**kw):
 ix={'role':0,'h':1,'shot':2,'w':4,'mode':5};return [r for r in rows if all(r[ix[k]]==v for k,v in kw.items())]
def ratio(a): return f'{sum(r[-1] for r in a)}/{len(a)}'
base=dict(role='A',w=2,mode='固定像素')
r1=[(h,ratio(subset(h=h,**base))) for h in res];r2=[(s,ratio(subset(h=1080,shot=s,**base))) for s in shots];r3=[(w,ratio(subset(role='A',h=1080,shot='中景',w=w,mode='固定像素'))) for w in widths];r5=[(m,ratio(subset(role='A',mode=m))) for m in ['固定像素','按分辨率缩放']];r6=[(r,ratio(subset(role=r))) for r in ['A','B']]
print(r1,r2,r3,r5,r6,len(rows))
# Visual report grid: pixels expanded for actual samples, no artistic claims
fontpath='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'; F=lambda n:ImageFont.truetype(fontpath,n)
im=Image.new('RGB',(1200,690),'#faf9f6'); dr=ImageDraw.Draw(im);dr.text((30,20),'Camera R1–R5 | 合成双线分辨实验',font=F(32),fill='#20242b');dr.text((30,67),'固定线宽 2px · 相位 0 · 放大显示实际像素覆盖（非角色实画）',font=F(20),fill='#535861')
for j,s in enumerate(shots):dr.text((220+j*188,110),s,font=F(23),fill='#242a32')
for i,h in enumerate(res):
 y=150+i*125;dr.text((32,y+24),f'{h}p',font=F(25),fill='#242a32')
 for j,g in enumerate(gaps):
  x=185+j*196;a,ok=sample(g*h/1080,2,0); vals=a[30:67]; tile=Image.fromarray(np.tile(np.rint((1-vals)*255).astype('uint8'),(8,1))).convert('RGB').resize((185,55),Image.Resampling.NEAREST);im.paste(tile,(x,y)); rr=subset(h=h,shot=shots[j],**base)[0];dr.text((x+3,y+60),f'{rr[6]:g}px / {rr[7]}/4 相位',font=F(17),fill='#242a32')
dr.text((30,655),'判据：双峰覆盖≥0.5、谷深≥0.25；四种亚像素相位均通过才算稳定。',font=F(17),fill='#535861');im.save(d/'03-分辨率景别实测.png')
report=f'''# 六轮实验回执（合成原型）\n\nR1 分辨率：A样本、固定2px、五景别，四相位均通过的景别数：{r1}。\nR2 景别：1080p、固定2px，五档：{r2}。景别标签对应人工指定线中心间距0.75/1.5/3/6/12px，不是相机测量。\nR3 线宽：1080p、中景间距3px：{r3}。\nR4 代理质量：100g / 1mg = 100000（按100g示例）；中间档未知，未称重。相同2px可标记不同代理结构，不能由P反推M。\nR5 交叉：A样本 {r5}；每模式100组合。固定像素和按分辨率缩放各有边界。\nR6 复测：第二合成样本B将线间距乘0.8：{r6}；并非真实第二角色。\n\n总计 {len(rows)} 组合 × 4相位 = {len(rows)*4} 次双线采样。水平截面的一维精确面积覆盖，非实际渲染引擎、人物美术或观察者盲测。判据双峰覆盖≥0.5且谷深≥0.25，四相位全通过才算稳定；这些阈值为暂定。\n\n尺标：R=(宽px,高px)，S=景别，P=线宽px，M=代理质量（g/mg或UNKNOWN），G=投影线中心间距px，结构ID必须保留。固定构图与纵横比时，P' = P×H'/H 可保持相对画幅线宽，但不能推出M。\n\n状态：R1/R2/R3/R5 合成测量完成；R4 只有用户锚点；R6 仅合成复测。真实角色、真实景别、实际质量、主观辨识均待验证。不改Linear或Git。\n'''
(d/'六轮回执.md').write_text(report,encoding='utf-8'); shutil.copy(__file__,d/'复现实验.py')
with open(d/'问题状态树.md','a',encoding='utf-8') as f:f.write('\n\n## 新增四变量与六轮回执\n'+report+'\n![[Camera-lineweight-v2/03-分辨率景别实测.png]]\n')
j=json.loads((d/'Camera.canvas').read_text());
for n in j['nodes']:
 if 'file' in n:n['file']=n['file'].replace('Camera-lineweight/','Camera-lineweight-v2/')
 if n['id']=='root':n['text']='# Camera · 联合尺标\nR/S/P/M/G 分离\nR1/2/3/5 合成测量完成；R4/6未验完。'
j['nodes'] += [{'id':'res','type':'text','x':520,'y':690,'width':420,'height':200,'text':'## R · 画幅分辨率\n720/1080/1440/2160p；固定16:9。\n同比缩放 P′=P×H′/H；不推出M。'},{'id':'receipt','type':'file','x':1700,'y':0,'width':700,'height':600,'file':'Camera-lineweight-v2/六轮回执.md'},{'id':'plot','type':'file','x':2450,'y':0,'width':960,'height':552,'file':'Camera-lineweight-v2/03-分辨率景别实测.png'}]
for a,b in [('root','res'),('res','receipt'),('receipt','plot')]:j['edges'].append({'id':a+'-'+b,'fromNode':a,'toNode':b,'fromSide':'right','toSide':'left'})
(d/'Camera.canvas').write_text(json.dumps(j,ensure_ascii=False,indent=2),encoding='utf-8')
# self-contained HTML
imgs=''.join(f'<figure><figcaption>{html.escape(n)}</figcaption><img src="data:image/png;base64,{base64.b64encode((d/n).read_bytes()).decode()}"></figure>' for n in ['03-分辨率景别实测.png','01-original.png','02-original.png'])
(p/'Camera-lineweight-v2.html').write_text('<!doctype html><meta charset=utf-8><title>Camera 六轮实验</title><style>body{font:17px system-ui;max-width:1200px;margin:30px auto;padding:20px;color:#242a32}img{max-width:100%}pre{white-space:pre-wrap;font:inherit;line-height:1.6}figure{margin:24px 0}</style><h1>Camera · 六轮实验回执</h1><pre>'+html.escape(report)+'</pre>'+imgs,encoding='utf-8')
# correct original relative embeds in copied markdown
f=d/'问题状态树.md';f.write_text(f.read_text().replace('Camera-lineweight/','Camera-lineweight-v2/'),encoding='utf-8')
with zipfile.ZipFile(p/'Camera-lineweight-v2.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in d.iterdir():z.write(f,f.relative_to(p))
for n in ['01-original.png','02-original.png']:assert hashlib.sha256((old/n).read_bytes()).digest()==hashlib.sha256((d/n).read_bytes()).digest()
assert len(rows)==400
