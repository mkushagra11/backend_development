console.log("JS loaded")
let homeEl = document.getElementById("homeScore")
let guestEl = document.getElementById("guestScore")
let countHome = 0
let countGuest = 0
console.log(homeEl)
console.log(guestEl)

function add1h() {
  countHome +=1
  homeEl.textContent = countHome
}

function add2h() {
  countHome +=2
  homeEl.textContent = countHome
}

function add3h() {
  countHome +=3
  homeEl.textContent = countHome
}

function add1g() {
  countGuest +=1
  guestEl.textContent = countGuest
}

function add2g() {
  countGuest +=2
  guestEl.textContent = countGuest
}

function add3g() {
  countGuest +=3
  guestEl.textContent = countGuest
  }

function resetGame() {
  homeEl.textContent = "00"
  guestEl.textContent = "00"
}