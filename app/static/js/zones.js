const pitch = document.getElementById("zonePitch");

const ROWS = 17;
const COLS = 21;

let zoneMap = []; // store zones

for (let row = 0; row < ROWS; row++) {
  zoneMap[row] = [];

  for (let col = 0; col < COLS; col++) {

    const cell = document.createElement("div");
    cell.className = "zone";
    cell.innerText = `${col},${row}`;
    cell.dataset.col = col;
    cell.dataset.row = row;

    pitch.appendChild(cell);

    zoneMap[row][col] = row * COLS + col; // unique zone ID
  }
}

/* 🔥 CLICK → ZONE ID */
function getZoneFromClick(x, y) {

  const rect = pitch.getBoundingClientRect();

  const cellWidth = rect.width / COLS;
  const cellHeight = rect.height / ROWS;

  const col = Math.floor(x / cellWidth);
  const row = Math.floor(y / cellHeight);

  const zoneId = row * COLS + col;

  return { zoneId, row, col };
}