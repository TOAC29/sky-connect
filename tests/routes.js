let ResizeObserver=class{observe(){}},dom={},document={getElementById(k){return dom[k]??={value:'',style:{},getContext(){return {fillRect(){},moveTo(){},save(){},restore(){},rotate(){},translate(){},quadraticCurveTo(){},stroke(){},lineTo(){},createLinearGradient(){return {addColorStop(){}}},scale(){},arc(){},beginPath(){},fill(){}}},focus(){},querySelector(){return null},querySelectorAll(){return []}}},createElement(){return this.getElementById('temp')},querySelector(){return this.getElementById('section')}},window={},innerWidth=900,innerHeight=800,Image=class{},addEventListener=()=>{},requestAnimationFrame=()=>{},setInterval=()=>{}
let html=require('fs').readFileSync('index.html','utf8').split('<script>')
let localStorage={getItem(){return this.data},setItem(k,v){this.data=v}}
new Function(html[1].split('</script>')[0])()
eval(html[2].split('</script>')[0]+`
const ref=require('fs').readFileSync('tests/reference.json','utf8'),expected=JSON.parse(ref)
for(let i=0;i<4;i++){
 let layers=new Map(),num=0
 for(let pair of bank[i]){
  let [s,t]=pair.split('-')
  if(!layers.has(s)){layers.clear();layers.set(s,bestLayer(s,i+2))}
  let result=layers.get(s).get(t)
  if(!result||Math.abs(result.km-expected[pair])>1e-6)throw Error(pair)
  num++
 }
 console.log('verified',num,i+1)
}
let original=bank[3];bank[3]=[]
if(!chooseGames().slice(-2).every(p=>bank[2].includes(p)))throw Error('fallback')
bank[3]=original
for(let pair of bank[0]){
 games[1]=pair;round=1;setup()
 const k=db[start][5].find(k=>db[k][5].includes(end)&&rawKm([start,k,end])>rawKm(answer)+5)
 if(!k)continue
 begin();pick(k);lock();results()
 if(points>=100||!points||!dom.panel.innerHTML.includes('Extra distance')||!dom.panel.innerHTML.includes('Almost!'))throw Error('detour')
 console.log(pair,k,answer,points,extra);break
}
`)
