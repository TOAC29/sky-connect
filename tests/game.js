let ResizeObserver=class{observe(){}},dom={},document={getElementById(k){return dom[k]??={value:'',style:{},getContext(){return {fillRect(){},moveTo(){},save(){},restore(){},rotate(){},translate(){},quadraticCurveTo(){},stroke(){},lineTo(){},createLinearGradient(){return {addColorStop(){}}},scale(){},arc(){},beginPath(){},fill(){}}},focus(){},querySelector(){return null},querySelectorAll(){return []}}},createElement(){return this.getElementById('temp')},querySelector(){return this.getElementById('section')}},window={},innerWidth=900,innerHeight=800,Image=class{},addEventListener=()=>{},requestAnimationFrame=()=>{},setInterval=()=>{}
let html=require('fs').readFileSync('index.html','utf8').split('<script>')
let localStorage={getItem(){return this.data},setItem(k,v){this.data=v}}
new Function(html[1].split('</script>')[0])()
eval(html[2].split('</script>')[0]+`
console.log(worlds[1].land.type, distance(['JFK','LHR']))
for(let run=0;run<50;run++){
 begin()
 for(let n=0;n<10;n++){
 if(needed!==levels[n]||seconds!==[20,20,20,30,30,30,40,40,40,40][n])throw Error('wrong level')
 if(!run)console.log(games[n],answer,seconds)
 for(let k of answer.slice(1,-1)){$('query').value=k;search();pick(matches[0])}
 lock();results();if(points!==100||!logbook[n].km)throw Error('score')
 nextRound()
 }
 if(!shareText(true).includes("1000/1,000")||!dom.panel.innerHTML.includes("Share score"))throw Error("scorecard");if(total!==1000||seenPairs.size!==(run+1)*10)throw Error('repeat')
 if(run<49)restart()
}
console.log('passed',seenPairs.size)
restart();begin();deadline=0;lock();results();console.log(logbook)
`)
