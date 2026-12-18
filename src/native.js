/* Capa nativa: en la app móvil, "descargar" guarda el archivo en caché y abre el menú de compartir del sistema.
   En el navegador normal no hace nada. */
(function () {
  var cap = window.Capacitor;
  if (!cap || !cap.isNativePlatform || !cap.isNativePlatform()) return;
  var FS = cap.Plugins && cap.Plugins.Filesystem, SH = cap.Plugins && cap.Plugins.Share;
  if (!FS || !SH) return;
  C.download = async function (name, text) {
    try {
      var data = btoa(unescape(encodeURIComponent(text)));
      var r = await FS.writeFile({ path: name, data: data, directory: 'CACHE' });
      await SH.share({ title: name, url: r.uri, dialogTitle: name });
    } catch (e) { /* el usuario canceló o no hay destino */ }
  };
  /* Copiar al portapapeles: usar el del WebView si existe */
  document.documentElement.classList.add('native');
})();
