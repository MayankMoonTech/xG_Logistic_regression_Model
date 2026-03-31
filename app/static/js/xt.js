/* Simple xT model based on column position */

function calculateXT(col) {

  // closer to goal → higher threat
  let xt = col / 20;  

  return parseFloat(xt.toFixed(2));
}