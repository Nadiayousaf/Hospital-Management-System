async function apiGet(url) {
    let res = await fetch("http://127.0.0.1:5000" + url);
    return await res.json();
}

async function apiPost(url, data) {
    let res = await fetch("http://127.0.0.1:5000" + url, {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify(data)
    });
    return await res.json();
}
