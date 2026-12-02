const timerButton = document.getElementById("timer-button");
const timerDisplay = document.getElementById("timer-display");
const timeInput = document.getElementById("time-input");

let timerRunning = false;
let startTime = 0;
let animationFrame;

function updateTimer() {
  const elapsed = (performance.now() - startTime) / 1000;
  timerDisplay.textContent = elapsed.toFixed(3);
  if (timerRunning) {
      animationFrame = requestAnimationFrame(updateTimer);
  }
}

timerButton.addEventListener("click", function () {
  if (!timerRunning) {
      timerRunning = true;
      startTime = performance.now();
      timerButton.textContent = "Stop Timer";
      timerButton.classList.replace("timer-start", "timer-stop");
      updateTimer();
  } else {
      timerRunning = false;
      cancelAnimationFrame(animationFrame);
      const finalTime = (performance.now() - startTime) / 1000;
      timerDisplay.textContent = finalTime.toFixed(3);
      timeInput.value = finalTime.toFixed(3);
      timeInput.readOnly = true;
      timerButton.textContent = "Start Timer";
      timerButton.classList.replace("timer-stop", "timer-start");
  }
});