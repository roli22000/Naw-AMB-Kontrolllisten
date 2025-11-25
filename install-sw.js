// install-sw.js

// Dieser Script registriert den Service‑Worker für die NAW/AMB Checkliste.
// Statt einer statischen 'service-worker.js' Datei verweisen wir hier auf die
// gehashte Version, damit stets die aktuellste Version verwendet wird. Diese
// Datei wird durch den Build‑Prozess generiert und muss hier manuell angegeben
// werden, wenn sich der Dateiname ändert.
// Registriert den Service Worker nur in unterstützten Umgebungen.
// Service Worker können nur über HTTPS oder auf localhost verwendet werden. Beim Öffnen
// der App über das `file://`‑Protokoll (z. B. direkt aus dem Dateisystem) schlägt die
// Registrierung fehl. Daher prüfen wir das Protokoll und überspringen die Registrierung
// entsprechend. Darüber hinaus sollte die registrierte Datei dem tatsächlichen Dateinamen
// des generierten Service Workers entsprechen.
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        const { protocol, hostname } = window.location;
        const canRegister = protocol === 'https:' || hostname === 'localhost';
        if (!canRegister) {
            console.log('Service Worker wird im aktuellen Protokoll nicht registriert:', protocol);
            return;
        }
        // Verwende den aktuellen generierten Service‑Worker‑Dateinamen. Falls sich der Name ändert,
        // bitte hier aktualisieren.
        navigator.serviceWorker.register('./6eaf37b7-7ea4-4281-9895-fe062a846bb1.js')
            .then(registration => {
                console.log('Service Worker erfolgreich registriert:', registration);
            })
            .catch(error => {
                console.log('Service Worker Registrierung fehlgeschlagen:', error);
            });
    });
}