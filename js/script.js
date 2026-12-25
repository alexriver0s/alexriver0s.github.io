/* ============================================================
   1. MENÚ HAMBURGUESA (solo se ve en celular)
   ============================================================ */
const botonMenu = document.getElementById('navToggle');
const listaLinks = document.getElementById('navLinks');

botonMenu.addEventListener('click', () => {
  const estaAbierto = listaLinks.classList.toggle('abierto');
  botonMenu.setAttribute('aria-expanded', estaAbierto);
});

// Al tocar un link del menu, se cierra solo
listaLinks.querySelectorAll('a').forEach((link) => {
  link.addEventListener('click', () => {
    listaLinks.classList.remove('abierto');
    botonMenu.setAttribute('aria-expanded', false);
  });
});

/* ============================================================
   2. AÑO AUTOMÁTICO EN EL PIE
   Evita que el sitio quede "viejo" cada 1 de enero.
   ============================================================ */
document.getElementById('anio').textContent = new Date().getFullYear();

/* ============================================================
   3. SELECTOR DE TIPO DE CITA
   Cada botón cambia el calendario que se muestra en el iframe.
   El iframe apunta a cal.com, un origen distinto al de esta web:
   el navegador lo aísla y ese código no puede tocar esta página.
   ============================================================ */
const USUARIO_CAL = 'alexriveros';
const marco = document.getElementById('calFrame');
const botonesCita = document.querySelectorAll('.agenda-tipo');

function elegirCita(boton) {
  botonesCita.forEach((b) => {
    b.classList.toggle('activo', b === boton);
    b.setAttribute('aria-pressed', b === boton);
  });
  const direccion = `https://cal.com/${USUARIO_CAL}/${boton.dataset.cal}` +
                    '?embed=true&theme=dark&layout=month_view';
  if (marco.src !== direccion) marco.src = direccion;
}

botonesCita.forEach((boton) => {
  boton.addEventListener('click', () => elegirCita(boton));
});

/* Enlaces como #cita-soporte-remoto: llevan a la agenda y además dejan
   elegido ese tipo de cita. Los usan las tarjetas y las páginas de servicio. */
function citaDesdeEnlace() {
  const boton = document.getElementById(location.hash.slice(1));
  if (boton && boton.classList.contains('agenda-tipo')) elegirCita(boton);
}
window.addEventListener('hashchange', citaDesdeEnlace);
citaDesdeEnlace();
