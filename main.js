const nav = document.querySelector('nav');
document.querySelector('.menu').onclick = () => nav.classList.toggle('open');
nav.onclick = () => nav.classList.remove('open');

if ('IntersectionObserver' in window && !location.hash.includes('static')) {
  document.documentElement.classList.add('js');
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.1 });
  document.querySelectorAll('.rv').forEach(el => io.observe(el));
}
