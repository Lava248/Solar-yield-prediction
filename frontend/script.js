
const API_URL = "https://solar-yield-prediction.onrender.com";

const form = document.getElementById("predictionForm");
const predictBtn = document.getElementById("predictBtn");
const errorMessage = document.getElementById("errorMessage");

// Check backend connection
async function checkAPI() {
    const statusText = document.getElementById("apiStatus");
    const statusDot = document.getElementById("statusDot");

    try {
        const response = await fetch(`${API_URL}/`);

        if (!response.ok) {
            throw new Error("API unavailable");
        }

        statusText.textContent = "API Connected";
        statusDot.style.background = "#9bdc83";

    } catch (error) {
        statusText.textContent = "API Offline";
        statusDot.style.background = "#ef7777";
    }
}

// Generate prediction
form.addEventListener("submit", async (event) => {
    event.preventDefault();

    errorMessage.textContent = "";
    predictBtn.disabled = true;
    predictBtn.textContent = "Generating prediction...";

    const inputData = {
        irradiance_w_m2: Number(document.getElementById("irradiance").value),
        temperature_c: Number(document.getElementById("temperature").value),
        humidity_percent: Number(document.getElementById("humidity").value),
        wind_speed_m_s: Number(document.getElementById("wind").value),
        panel_capacity_kw: Number(document.getElementById("capacity").value),
        sunshine_hours: Number(document.getElementById("sunshine").value),
        cloud_cover_percent: Number(document.getElementById("cloud").value)
    };

    try {
        const response = await fetch(`${API_URL}/predict`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(inputData)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.detail
                    ? JSON.stringify(result.detail)
                    : "Prediction failed"
            );
        }

        if (!result.success) {
            throw new Error("Prediction failed");
        }

        // Display prediction
        const energy = result.predicted_energy_kwh;

        document.getElementById("resultValue").textContent =
            energy.toFixed(2);

        document.getElementById("resultMessage").textContent =
            "Prediction generated successfully using your solar conditions.";

        // Visual indicator (display scale only)
        const barWidth = Math.min((energy / 100) * 100, 100);
        document.getElementById("resultBar").style.width =
            `${barWidth}%`;

        // Refresh history
        await loadHistory();

    } catch (error) {
        errorMessage.textContent =
            "Error: " + error.message;
    } finally {
        predictBtn.disabled = false;
        predictBtn.innerHTML = 'Predict Energy <span>→</span>';
    }
});

// Load prediction history
async function loadHistory() {
    const table = document.getElementById("historyTable");

    try {
        const response = await fetch(`${API_URL}/history`);

        if (!response.ok) {
            throw new Error("Could not load history");
        }

        const data = await response.json();

        if (!data.history || data.history.length === 0) {
            table.innerHTML = `
                <tr>
                    <td colspan="5" class="empty">
                        No predictions yet. Generate your first prediction.
                    </td>
                </tr>
            `;
            return;
        }

        const records = [...data.history].reverse();

        table.innerHTML = records.map((record, index) => {
            const date = new Date(record.created_at);

            return `
                <tr>
                    <td>${index + 1}</td>
                    <td>${date.toLocaleString()}</td>
                    <td>${Number(record.input.panel_capacity_kw).toFixed(2)} kW</td>
                    <td>${Number(record.input.irradiance_w_m2).toFixed(2)} W/m²</td>
                    <td class="energy">
                        ${Number(record.predicted_energy_kwh).toFixed(2)} kWh
                    </td>
                </tr>
            `;
        }).join("");

    } catch (error) {
        table.innerHTML = `
            <tr>
                <td colspan="5" class="empty">
                    Unable to load prediction history.
                </td>
            </tr>
        `;
    }
}

// Clear history
document.getElementById("clearHistoryBtn")
    .addEventListener("click", async () => {

        const confirmed = confirm(
            "Are you sure you want to delete all prediction history?"
        );

        if (!confirmed) return;

        try {
            const response = await fetch(`${API_URL}/history`, {
                method: "DELETE"
            });

            if (!response.ok) {
                throw new Error("Could not clear history");
            }

            document.getElementById("resultValue").textContent = "--";
            document.getElementById("resultBar").style.width = "0%";
            document.getElementById("resultMessage").textContent =
                "Enter solar conditions to generate a prediction.";

            await loadHistory();

        } catch (error) {
            alert(error.message);
        }
    });

// Start dashboard
checkAPI();
loadHistory();
