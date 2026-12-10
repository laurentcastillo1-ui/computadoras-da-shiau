'use strict';
const snow = document.getElementById('snow');
const fragment = document.createDocumentFragment();
for(let i=0;i<65;i++){
  const flake = document.createElement('span');
  flake.className='flake';
  flake.textContent=i%3===0?'❄':i%3===1?'✻':'•';
  const duration=8+Math.random()*13;
  for(const [name,value] of Object.entries({'--x':Math.random()*100+'%','--size':8+Math.random()*16+'px','--opacity':.25+Math.random()*.65,'--duration':duration+'s','--delay':-Math.random()*duration+'s','--drift':Math.random()*100-50+'px'})) flake.style.setProperty(name,value);
  fragment.appendChild(flake);
}
snow.appendChild(fragment);
document.getElementById('enter-store').addEventListener('click',()=>{try{sessionStorage.setItem('dashiau_navidad_v1','1');}catch(_){} });
