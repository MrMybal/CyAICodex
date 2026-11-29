'use strict';
let updateBusy = false;
const updateLabels = {
  idle: 'Rechercher une nouvelle version avec CyInstaller.',
  checking: 'Vérification des mises à jour…',
  available: 'Une nouvelle version est disponible.',
  ready: 'La mise à jour est téléchargée et vérifiée.',
  current: 'CyAICodex est à jour.',
  cached: 'Hors connexion : résultat en cache, sans vérification récente.',
  window: 'La fenêtre CyInstaller est ouverte. Enregistrez votre travail avant de confirmer. « Plus tard » laisse le serveur actif.',
  migration: 'Exécutez le premier setup CyInstaller hors ligne pour activer les mises à jour signées. Consultez la documentation pour préserver votre bibliothèque.',
  repair: 'Cette installation nécessite une réparation avec CyInstaller.',
  development: 'Compilation de développement : mises à jour désactivées. Utilisez une installation CyInstaller pour les tester.',
  error: 'La vérification a échoué.'
};
function renderUpdates(value, fill = false) {
  $('#update-version').textContent = 'CyAICodex ' + value.current_version + (value.available ? ' → ' + value.latest_version : '');
  $('#update-status').textContent = uiFragment(updateLabels[value.status] || updateLabels.error)
    + (value.status === 'error' && value.engine_code != null ? ' (CyInstaller ' + value.engine_code + ')' : '')
    + (value.message ? '\n' + value.message : '')
    + (value.offline && value.status !== 'cached' ? '\n' + uiFragment(updateLabels.cached) : '');
  $('#update-install').hidden = !value.install_supported;
  const busy = updateBusy || value.status === 'window';
  $('#update-install').disabled = busy;
  $('#update-check').disabled = busy || !value.install_supported;
  $('#update-notice').hidden = !value.available;
  $('#update-downloads').hidden = !['migration', 'repair'].includes(value.mode);
  for (const field of $('#updates-form').elements) field.disabled = busy || !value.install_supported;
  if (fill) {
    const f = $('#updates-form');
    f.elements.automatic.checked = value.automatic;
    f.elements.channel.value = value.channel;
    f.elements.auto_download.checked = value.auto_download;
  }
}
async function refreshUpdates() { renderUpdates(await api('/updates'), true); }
$('#updates-form').addEventListener('submit', guarded(async e => {
  e.preventDefault(); const f = e.target;
  renderUpdates(await send('/updates/settings', {
    automatic: f.elements.automatic.checked, channel: f.elements.channel.value,
    auto_download: f.elements.auto_download.checked
  }, 'PUT'), true);
  notify(uiFragment('Paramètres enregistrés et appliqués.'));
}));
$('#update-check').addEventListener('click', guarded(async () => {
  updateBusy = true; $('#update-check').disabled = true;
  $('#update-status').textContent = uiFragment(updateLabels.checking);
  try { renderUpdates(await send('/updates/check', {})); }
  finally { updateBusy = false; await refreshUpdates(); }
}));
$('#update-install').addEventListener('click', guarded(async () => {
  updateBusy = true; $('#update-install').disabled = true;
  try { renderUpdates(await send('/updates/install', {})); }
  catch (error) { $('#update-status').textContent = error.message; throw error; }
  finally { updateBusy = false; await refreshUpdates(); }
}));
$('#update-notice').addEventListener('click', guarded(async () => { await changePage('settings'); $('#updates-panel').scrollIntoView({behavior:'smooth'}); }));
setInterval(async () => { if (!updateBusy) { try { renderUpdates(await api('/updates')); } catch (_) {} } }, 30000);
