document.getElementById("output").addEventListener("input", function() {
  const text = this.textContent;
  document.body.style.backgroundColor = text;
 
});
function keyDownHandler(event) {
  document.write("key pressed: " + event.key);
}