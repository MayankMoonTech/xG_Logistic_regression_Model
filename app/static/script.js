function calculate() {
  const data = {
    distance: parseFloat(document.getElementById("distance").value),
    angle: parseFloat(document.getElementById("angle").value),
    shot_type: parseInt(document.getElementById("shot_type").value),
    press: parseInt(document.getElementById("press").value),
    balance: parseInt(document.getElementById("balance").value)
  };

  fetch("/calculate", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  })
  .then(res => res.json())
  .then(d => {
    document.getElementById("result").innerText = "xG: " + d.xg;
    document.getElementById("summary").innerText = d.summary;
  });
}