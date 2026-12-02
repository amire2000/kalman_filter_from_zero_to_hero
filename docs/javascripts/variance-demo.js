function bindVarianceDemos() {
  document.querySelectorAll("[data-variance-demo]:not([data-variance-bound])").forEach((demo) => {
    demo.dataset.varianceBound = "true";
    const slider = demo.querySelector("[data-variance-slider]");
    const sigmaOutputs = demo.querySelectorAll("[data-sigma-output]");
    const varianceOutput = demo.querySelector("[data-variance-output]");
    const curve = demo.querySelector("[data-normal-curve]");
    const area = demo.querySelector("[data-standard-area]");
    const lowBound = demo.querySelector("[data-low-bound]");
    const highBound = demo.querySelector("[data-high-bound]");
    const lowLabel = demo.querySelector("[data-low-label]");
    const highLabel = demo.querySelector("[data-high-label]");
    const toggle = demo.querySelector("[data-variance-toggle]");
    const left = 54;
    const right = 546;
    const baseline = 235;
    const peak = 52;
    const minimumX = -5;
    const maximumX = 5;
    let animationTimer = null;
    let previousTime = null;
    let direction = 1;

    const chartX = (value) => left + ((value - minimumX) / (maximumX - minimumX)) * (right - left);
    const chartY = (value, sigma) => baseline - Math.exp(-0.5 * (value / sigma) ** 2) * (baseline - peak);

    const draw = () => {
      const sigma = Number(slider.value);
      const points = [];
      const areaPoints = [`M ${chartX(-sigma).toFixed(1)} ${baseline}`];

      for (let index = 0; index <= 160; index += 1) {
        const value = minimumX + (index / 160) * (maximumX - minimumX);
        const point = `${chartX(value).toFixed(1)} ${chartY(value, sigma).toFixed(1)}`;
        points.push(`${index === 0 ? "M" : "L"} ${point}`);

        if (value >= -sigma && value <= sigma) {
          areaPoints.push(`L ${point}`);
        }
      }

      areaPoints.push(`L ${chartX(sigma).toFixed(1)} ${baseline} Z`);
      curve.setAttribute("d", points.join(" "));
      area.setAttribute("d", areaPoints.join(" "));
      lowBound.setAttribute("x1", chartX(-sigma));
      lowBound.setAttribute("x2", chartX(-sigma));
      highBound.setAttribute("x1", chartX(sigma));
      highBound.setAttribute("x2", chartX(sigma));
      lowLabel.setAttribute("x", chartX(-sigma));
      highLabel.setAttribute("x", chartX(sigma));
      lowLabel.textContent = `−σ (${(-sigma).toFixed(1)})`;
      highLabel.textContent = `+σ (${sigma.toFixed(1)})`;
      sigmaOutputs.forEach((output) => {
        output.textContent = sigma.toFixed(1);
      });
      varianceOutput.textContent = (sigma ** 2).toFixed(2);
    };

    const stopAnimation = () => {
      if (animationTimer !== null) clearInterval(animationTimer);
      animationTimer = null;
      previousTime = null;
      toggle.textContent = "Animate σ";
      toggle.setAttribute("aria-pressed", "false");
    };

    const animate = () => {
      if (!demo.isConnected) {
        stopAnimation();
        return;
      }

      const time = performance.now();
      if (previousTime !== null) {
        let sigma = Number(slider.value) + direction * (time - previousTime) * 0.0012;
        if (sigma >= 2.8 || sigma <= 0.5) {
          sigma = Math.min(2.8, Math.max(0.5, sigma));
          direction *= -1;
        }
        slider.value = sigma.toFixed(2);
        draw();
      }
      previousTime = time;
    };

    slider.addEventListener("input", () => {
      stopAnimation();
      draw();
    });

    toggle.addEventListener("click", () => {
      if (animationTimer !== null) {
        stopAnimation();
        return;
      }
      toggle.textContent = "Stop animation";
      toggle.setAttribute("aria-pressed", "true");
      previousTime = performance.now();
      animationTimer = setInterval(animate, 30);
    });

    draw();
  });
}

if (typeof document$ === "undefined") bindVarianceDemos();
else document$.subscribe(bindVarianceDemos);
