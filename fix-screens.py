# The wording found wrong or too long on the real screens: msgid -> [old, new]. Edits tr-NN.txt.
import json,glob,re,sys
sys.stdout.reconfigure(encoding='utf8')
W={
"Changed the floor of {name}: {from} → {to}":"Изменён пол: {name}, {from} → {to}",
"Overdue":"Просрочка","Expiring":"Истекает","See all on Expiring":"Открыть «Истекает»",
"Scan a label":"Скан этикетки","Export CSV":"Экспорт CSV","Merge into…":"Слить с…",
"Hide <0>{personal}</0>":"Скрыть локацию «<0>{personal}</0>»",
"Only you, nothing yet. Captures with no location land here":"Только вы, пока пусто. Сюда попадает всё, что добавлено без локации",
"{repo} in the repository":"{repo} в репозитории","{0} unknown":"неизвестно: {0}",
"~{0} tokens":"~{0} токенов","~{0} tokens, image included":"~{0} токенов, с изображением",
"AI assistant":"ИИ-помощник","AI capture and the assistant":"Добавление с ИИ и помощник",
"AI capture and the assistant come on in any preset once an AI provider is connected.":"Добавление с ИИ и помощник включатся в любом наборе, когда будет подключён провайдер ИИ.",
"Capture":"Съёмка","Capture & Inbox":"Съёмка и входящие","Capture mode":"Режим съёмки",
}
SUB=[('в разделе «Добавление»','в разделе «Съёмка»'),('раздел «Добавление»','раздел «Съёмка»'),('откроются в «Добавлении»','откроются в разделе «Съёмка»')]
hit=set(); batches=set(); log=[]
for f in sorted(glob.glob('.tmp/ru/batch-*.json')):
    n=re.search(r'batch-(\d+)',f)[1]; ms=json.load(open(f,encoding='utf8'))['messages']
    p=f'.tmp/ru/tr-{n}.txt'; L=open(p,encoding='utf8').read().split('\n'); ch=False
    for k,line in enumerate(L):
        m=re.match(r'(\d+)\|(.*)$',line)
        if not m: continue
        en=ms[int(m[1])]['msgid']; new=W.get(en)
        if new: hit.add(en)
        else:
            new=m[2]
            for a,b in SUB: new=new.replace(a,b)
        if new!=m[2]: log.append((n,en,m[2],new)); L[k]=f'{m[1]}|{new}'; ch=True
    if ch: open(p,'w',encoding='utf8',newline='\n').write('\n'.join(L)); batches.add(n)
print('not found:',set(W)-hit)
for x in log: print(x[0],'|',x[1][:90],'|',x[2][:110],'→',x[3][:130])
json.dump(log,open('.tmp/ru/fix-screens.json','w',encoding='utf8'),ensure_ascii=False)
open('.tmp/ru/fix-batches','w').write(' '.join(sorted(batches)))
