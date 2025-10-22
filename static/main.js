// Simple language toggle: switches labels between English and Chinese
(function(){
  const toggle = document.getElementById('langToggle');
  if(!toggle) return;
  const enLabels = document.querySelectorAll('.label-en');
  const zhLabels = document.querySelectorAll('.label-zh');
  const chSubtitle = document.getElementById('chineseSubtitle');
  const moodZh = document.getElementById('mood_zh');
  const moodEn = document.getElementById('mood');

  let zh = false;
  toggle.addEventListener('click', ()=>{
    zh = !zh;
    enLabels.forEach(n=>n.style.display = zh ? 'none' : 'block');
    zhLabels.forEach(n=>n.style.display = zh ? 'block' : 'none');
    chSubtitle.style.display = zh ? 'block' : 'none';
    toggle.textContent = zh ? 'EN' : '中文';
  });

  // If Chinese mood provided, copy into the main mood input before submit
  const form = document.querySelector('form');
  if(form){
    form.addEventListener('submit', ()=>{
      if(zh && moodZh && moodEn){
        // copy the Chinese text into the main mood field so server receives it
        moodEn.value = moodZh.value;
      }
    });
  }
})();
