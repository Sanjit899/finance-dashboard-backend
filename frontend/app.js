// =======================================
// 🔐 TOKEN MANAGEMENT (Persistent)
// =======================================
let token = localStorage.getItem("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiNjljZDQ5MDgzNDdmMzNhMDJjYjA2NjI3Iiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzc1MTE5MjczfQ.xgcaJd-bBGJG1OSi7ekUBd0tyUGEGc9z4CNxSQQTK_U") || "";


// =======================================
// 🔐 LOGIN FUNCTION
// =======================================
async function login() {
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    try {
        const res = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ email, password })
        });

        const data = await res.json();

        console.log("Login response:", data);

        if (res.status !== 200) {
            alert(data.error || "Login failed");
            return;
        }

        // ✅ Save token correctly
        token = data.token;
        localStorage.setItem("token", token);

        alert("Login successful ✅");

    } catch (error) {
        console.error("Login error:", error);
        alert("Something went wrong during login");
    }
}


// =======================================
// 📊 LOAD DASHBOARD
// =======================================
async function loadDashboard() {
    if (!token) {
        alert("Please login first ❗");
        return;
    }

    try {
        const res = await fetch("http://127.0.0.1:5000/dashboard/summary", {
            method: "GET",
            headers: {
                "Authorization": "Bearer " + token
            }
        });

        const result = await res.json();

        console.log("Dashboard response:", result);

        // 🔐 Handle expired token
        if (res.status === 401) {
            alert("Session expired. Please login again ❗");
            logout();
            return;
        }

        if (!result.success) {
            alert(result.message || "Failed to load dashboard");
            return;
        }

        const data = result.data;

        document.getElementById("dashboard").innerHTML = `
            <h3>Dashboard Summary</h3>
            <p><strong>Total Income:</strong> ${data.total_income}</p>
            <p><strong>Total Expense:</strong> ${data.total_expense}</p>
            <p><strong>Net Balance:</strong> ${data.net_balance}</p>
        `;

    } catch (error) {
        console.error("Dashboard error:", error);
        alert("Something went wrong while loading dashboard");
    }
}


// =======================================
// 🚪 LOGOUT FUNCTION
// =======================================
function logout() {
    localStorage.removeItem("token");
    token = "";

    alert("Logged out successfully 👋");

    document.getElementById("dashboard").innerHTML = "";
}