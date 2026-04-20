// ====== Apartments dataset ======
const APTS = [
  {rooms:'Студия',area:26,floor:5,price:5200000,term:2026,project:'Парк Северный',img:'https://images.unsplash.com/photo-1502672023488-70e25813eb80?auto=format&fit=crop&w=800&q=70'},
  {rooms:'1',area:38,floor:9,price:6400000,term:2026,project:'Парк Северный',img:'https://images.unsplash.com/photo-1493663284031-b7e3aefcae8e?auto=format&fit=crop&w=800&q=70'},
  {rooms:'2',area:56,floor:12,price:8900000,term:2027,project:'Парк Северный',img:'https://images.unsplash.com/photo-1484154218962-a197022b5858?auto=format&fit=crop&w=800&q=70'},
  {rooms:'3',area:78,floor:7,price:12400000,term:2027,project:'Речной Квартал',img:'https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?auto=format&fit=crop&w=800&q=70'},
  {rooms:'Студия',area:24,floor:3,price:4800000,term:2027,project:'Яблоневый Сад',img:'https://images.unsplash.com/photo-1505691938895-1758d7feb511?auto=format&fit=crop&w=800&q=70'},
  {rooms:'1',area:41,floor:15,price:7200000,term:2026,project:'Green Park',img:'https://images.unsplash.com/photo-1567767292278-a4f21aa2d36e?auto=format&fit=crop&w=800&q=70'},
  {rooms:'2',area:62,floor:20,price:14900000,term:2028,project:'Высота Центр',img:'https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?auto=format&fit=crop&w=800&q=70'},
  {rooms:'4+',area:112,floor:22,price:22500000,term:2028,project:'Высота Центр',img:'https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=800&q=70'},
  {rooms:'3',area:84,floor:10,price:11400000,term:2028,project:'Солнечный Берег',img:'https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=800&q=70'},
  {rooms:'2',area:58,floor:6,price:9400000,term:2026,project:'Green Park',img:'https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?auto=format&fit=crop&w=800&q=70'},
  {rooms:'1',area:36,floor:11,price:6100000,term:2027,project:'Яблоневый Сад',img:'https://images.unsplash.com/photo-1560185007-cde436f6a4d0?auto=format&fit=crop&w=800&q=70'},
  {rooms:'Студия',area:28,floor:14,price:5900000,term:2028,project:'Солнечный Берег',img:'https://images.unsplash.com/photo-1586023492125-27b2c045efd7?auto=format&fit=crop&w=800&q=70'},
  {rooms:'1',area:39,floor:8,price:6800000,term:2027,project:'Парк Северный',img:'https://images.unsplash.com/photo-1522771739844-6a9f6d5f14af?auto=format&fit=crop&w=800&q=70'},
  {rooms:'2',area:64,floor:14,price:13200000,term:2026,project:'Речной Квартал',img:'https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=800&q=70'},
  {rooms:'3',area:88,floor:17,price:16900000,term:2028,project:'Высота Центр',img:'https://images.unsplash.com/photo-1554995207-c18c203602cb?auto=format&fit=crop&w=800&q=70'},
  {rooms:'2',area:54,floor:9,price:7900000,term:2027,project:'Яблоневый Сад',img:'https://images.unsplash.com/photo-1533090161767-e6ffed986c88?auto=format&fit=crop&w=800&q=70'},
  {rooms:'Студия',area:25,floor:11,price:6100000,term:2026,project:'Green Park',img:'https://images.unsplash.com/photo-1540518614846-7eded433c457?auto=format&fit=crop&w=800&q=70'},
  {rooms:'3',area:82,floor:5,price:10900000,term:2028,project:'Солнечный Берег',img:'https://images.unsplash.com/photo-1502005229762-cf1b2da7c5d6?auto=format&fit=crop&w=800&q=70'},
];

const fmt = n => n.toLocaleString('ru-RU').replace(/,/g,' ') + ' ₽';

function aptCard(a){
  return `
    <article class="apt">
      <div class="apt__img" style="background-image:url('${a.img}')"></div>
      <div class="apt__body">
        <span class="apt__project">ЖК «${a.project}» · ${a.term}</span>
        <span class="apt__title">${a.rooms === 'Студия' ? 'Студия' : a.rooms + '-комн.'} ${a.area} м²</span>
        <span class="apt__meta">
          <span>🏢 ${a.floor} этаж</span>
          <span>📐 ${a.area} м²</span>
        </span>
        <span class="apt__price">${fmt(a.price)}</span>
      </div>
    </article>`;
}

function getAptsContainer(){
  return document.getElementById('apartments') || document.getElementById('apartments-list');
}

function renderApts(list){
  const wrap = getAptsContainer();
  if (!wrap) return;
  wrap.innerHTML = list.map(aptCard).join('');
  const countEl = document.getElementById('count');
  if (countEl) countEl.textContent = list.length;
}

function applyFilter(){
  const r  = document.getElementById('f-rooms')?.value || '';
  const p  = document.getElementById('f-price')?.value || '';
  const t  = document.getElementById('f-term')?.value || '';
  const pr = document.getElementById('f-project')?.value || '';
  let res = APTS.slice();
  if (r) res = res.filter(a => a.rooms === r);
  if (p) {
    const lim = parseFloat(p);
    if (lim === 100) res = res.filter(a => a.price >= 15000000);
    else res = res.filter(a => a.price <= lim * 1000000);
  }
  if (t) res = res.filter(a => String(a.term) === t);
  if (pr) res = res.filter(a => a.project === pr);
  renderApts(res);
}

// Initial render respects hidden f-project on detail pages
if (getAptsContainer()) applyFilter();

// ====== Mortgage calculator ======
function bindRange(id, formatter){
  const input = document.getElementById(id);
  if (!input) return;
  const out = document.getElementById(id + '-out');
  const upd = () => { if (out) out.textContent = formatter(+input.value); };
  input.addEventListener('input', () => { upd(); calcMortgage(); });
  upd();
}
bindRange('m-price', v => v.toLocaleString('ru-RU').replace(/,/g,' ') + ' ₽');
bindRange('m-down',  v => v.toLocaleString('ru-RU').replace(/,/g,' ') + ' ₽');
bindRange('m-term',  v => v + ' лет');
bindRange('m-rate',  v => v.toFixed(1) + '%');

function calcMortgage(){
  const priceEl = document.getElementById('m-price');
  if (!priceEl) return;
  const P = +priceEl.value - +document.getElementById('m-down').value;
  const n = +document.getElementById('m-term').value * 12;
  const r = +document.getElementById('m-rate').value / 100 / 12;
  const mEl = document.getElementById('m-monthly');
  const oEl = document.getElementById('m-over');
  if (P <= 0) { if (mEl) mEl.textContent = '—'; if (oEl) oEl.textContent = '—'; return; }
  const pay = r === 0 ? P/n : P * r * Math.pow(1+r,n) / (Math.pow(1+r,n) - 1);
  const total = pay * n;
  if (mEl) mEl.textContent = Math.round(pay).toLocaleString('ru-RU').replace(/,/g,' ') + ' ₽';
  if (oEl) oEl.textContent = Math.round(total - P).toLocaleString('ru-RU').replace(/,/g,' ') + ' ₽';
}
calcMortgage();

// ====== Modal ======
const modal = document.getElementById('modal');
if (modal) {
  document.querySelectorAll('[data-open="callback"]').forEach(b => b.addEventListener('click', e => { e.preventDefault(); modal.hidden = false; }));
  modal.querySelectorAll('[data-close]').forEach(el => el.addEventListener('click', () => modal.hidden = true));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') modal.hidden = true; });
}

// ====== Form submit (demo) ======
function submitForm(form){
  const toast = document.getElementById('toast');
  if (toast) {
    toast.textContent = 'Спасибо! Менеджер свяжется с вами в ближайшее время.';
    toast.hidden = false;
    setTimeout(() => toast.hidden = true, 4000);
  }
  form.reset();
  if (modal) modal.hidden = true;
}

// ====== Burger nav ======
const burger = document.getElementById('burger');
const nav = document.querySelector('.nav');
if (burger && nav) {
  burger.addEventListener('click', () => nav.classList.toggle('open'));
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => nav.classList.remove('open')));
}
