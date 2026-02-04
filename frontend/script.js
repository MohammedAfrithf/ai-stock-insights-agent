async function analyze() {
  const stock = document.getElementById("stock").value;
  const question = document.getElementById("question").value;
  const responseDiv = document.getElementById("response");

  responseDiv.innerText = "Analyzing... ⏳";

  try {
    const res = await fetch("http://127.0.0.1:5000/analyze", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        stock: stock,
        question: question
      })
    });

    const data = await res.json();
    responseDiv.innerHTML = marked.parse(data.response);



  } catch (error) {
    responseDiv.innerText = "❌ Error connecting to backend";
  }
}
