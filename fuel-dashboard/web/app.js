const API = "http://127.0.0.1:8001/stations";

function cheapestPetrol(stations) {
  return stations.reduce((best, s) => (s.petrol < best.petrol ? s : best));
}

function render(stations) {
  const best = cheapestPetrol(stations);
  document.getElementById("summary").textContent =
    `${stations.length} stations. Cheapest petrol: ${best.name} at NGN ${best.petrol}/L`;
  document.getElementById("rows").innerHTML = stations
    .map((s) => `<tr class="${s.id === best.id ? "cheapest" : ""}">
      <td>${s.name}</td><td>${s.city}</td><td>${s.petrol}</td><td>${s.diesel}</td><td>${s.updated}</td></tr>`)
    .join("");
}

async function load() {
  const city = document.getElementById("city").value;
  const url = city ? `${API}?city=${encodeURIComponent(city)}` : API;
  const response = await fetch(url);
  render(await response.json());
}

document.getElementById("city").addEventListener("change", load);
load();
