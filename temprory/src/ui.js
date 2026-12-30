export function updateHud(text) {
  const el = document.getElementById('ui');
  if (el) el.textContent = text;
}