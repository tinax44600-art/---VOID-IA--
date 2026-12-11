<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>VOID IA</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #000;
    color: white;
    font-family: Arial, sans-serif;
}

header {
    padding: 22px;
    text-align: center;
    border-bottom: 1px solid #222;
    font-size: 23px;
    letter-spacing: 3px;
}

main {
    max-width: 750px;
    margin: auto;
    padding: 20px;
}

#messages {
    height: 65vh;
    overflow-y: auto;
    padding: 10px;
}

.message {
    padding: 13px;
    margin: 12px 0;
    border-radius: 10px;
    line-height: 1.5;
    white-space: pre-wrap;
}

.user {
    background: #202020;
}

.bot {
    background: #101010;
}

form {
    display: flex;
    gap: 8px;
    position: sticky;
    bottom: 10px;
}

input {
    flex: 1;
    min-width: 0;
    padding: 15px;
    background: #151515;
    color: white;
    border: 1px solid #333;
    border-radius: 10px;
    font-size: 16px;
}

button {
    padding: 12px 18px;
    background: white;
    color: black;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}
</style>
</head>

<body>

<header>——void-ia——</header>

<main>
    <div id="messages"></div>

    <form id="chat">
        <input id="question" placeholder="Écris ton message..." autocomplete="off">
        <button type="submit">Envoyer</button>
    </form>
</main>

<script>
const messages = document.getElementById("messages");
const form = document.getElementById("chat");
const input = document.getElementById("question");

let history = JSON.parse(localStorage.getItem("void-history") || "[]");

function displayMessage(role, text) {
    const div = document.createElement("div");
    div.className = "message " + role;
    div.textContent = text;
    messages.appendChild(div);
    messages.scrollTop = messages.scrollHeight;
}

history.forEach(item => displayMessage(item.role, item.text));

if (history.length === 0) {
    displayMessage("bot", "Bonjour ! Je suis PicoGPT, l'assistant de VOID IA.");
}

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const question = input.value.trim();
    if (!question) return;

    input.value = "";

    history.push({role: "user", text: question});
    displayMessage("user", question);

    localStorage.setItem("void-history", JSON.stringify(history));

    const loading = document.createElement("div");
    loading.className = "message bot";
    loading.textContent = "PicoGPT réfléchit...";
    messages.appendChild(loading);

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({messages: history})
        });

        if (!response.ok) throw new Error("Erreur serveur");

        const data = await response.json();
        loading.remove();

        const answer = data.reply || "Je n'ai pas reçu de réponse.";
        history.push({role: "bot", text: answer});
        displayMessage("bot", answer);

        localStorage.setItem("void-history", JSON.stringify(history));

    } catch (error) {
        loading.textContent = "PicoGPT n'est pas encore connecté. La configuration de l'IA reste à faire.";
    }
});
</script>

</body>
</html>
