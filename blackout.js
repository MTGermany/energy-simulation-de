let blackoutHappened = false;

const blackoutOverlay = document.getElementById('blackout-overlay');
const nextTryBtn = document.getElementById('next-try-btn');

// Wird beim Abbruch der 8760h-Schleife genau einmal aufgerufen
function checkSimulationState() {
  if (blackoutHappened) {
    blackoutOverlay.style.display = 'block';
    blackoutOverlay.classList.add('flicker-effect'); // standard: no infinite loop
  }
}

// Event-Handler für "Next Try"
nextTryBtn.addEventListener('click', () => {
  blackoutHappened = false;
  
  blackoutOverlay.style.display = 'none';
  blackoutOverlay.classList.remove('flicker-effect'); // Wichtig für den nächsten Durchlauf
  
  // Optional: Simulator zurücksetzen
  // resetSimulation();
});
