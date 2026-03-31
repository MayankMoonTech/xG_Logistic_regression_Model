pitch.addEventListener("click", function(e) {

  const rect = pitch.getBoundingClientRect();
  const x = e.clientX - rect.left;
  const y = e.clientY - rect.top;

  // 🔥 GET ZONE
  const { zoneId, row, col } = getZoneFromClick(x, y);

  // 🔥 xT CALCULATION
  const xt = calculateXT(col);

  console.log("Zone ID:", zoneId, "Row:", row, "Col:", col, "xT:", xt);

  // (existing xG code continues...)
});