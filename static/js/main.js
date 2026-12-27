function makeBarChart(id, labels, values, label) {
  const canvas = document.getElementById(id);
  if (!canvas || typeof Chart === "undefined") return;
  new Chart(canvas, {
    type: "bar",
    data: { labels, datasets: [{ label, data: values, backgroundColor: ["#3d70e8","#7d6be8","#36b5c4","#55b78d","#f0ad58"], borderRadius: 7, maxBarThickness: 42 }] },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: { legend: { display: false }, tooltip: { backgroundColor: "#17233b", padding: 10 } },
      scales: {
        x: { grid: { display: false }, ticks: { color: "#8290a4", font: { family: "Inter", size: 10 } }, border: { display: false } },
        y: { beginAtZero: true, grid: { color: "#edf0f5" }, ticks: { color: "#9aa5b6", font: { family: "Inter", size: 9 } }, border: { display: false } }
      }
    }
  });
}