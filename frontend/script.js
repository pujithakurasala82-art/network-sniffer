async function fetchPackets() {
    try {
        const response = await fetch("http://localhost:5000/packets");
        const data = await response.json();

        const table = document.getElementById("packetTable");
        table.innerHTML = "";

        data.reverse().forEach(packet => {
            const row = `
                <tr>
                    <td>${packet.src}</td>
                    <td>${packet.dst}</td>
                    <td>${packet.protocol}</td>
                    <td>${packet.payload}</td>
                </tr>
            `;
            table.innerHTML += row;
        });

    } catch (err) {
        console.error("Error fetching packets:", err);
    }
}

// refresh every 2 seconds
setInterval(fetchPackets, 2000);