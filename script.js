async function enableDyslexia(){
    document.body.classList.add("dyslexia-mode");
    try {
        const response = await fetch('http://localhost:5000/api/adaptive/toggle-dyslexia', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        const data = await response.json();
        alert(data.message);
        console.log(data.message);
        loadSettings();  // Reload settings
    } catch (error) {
        alert('Error: ' + error.message);
        console.error('Error toggling dyslexia mode:', error);
    }
}



async function enableFocusMode(){
    document.body.classList.add("adhd-mode");
    try {
        const response = await fetch('http://localhost:5000/api/adaptive/toggle-adhd', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        const data = await response.json();
        alert(data.message);
        console.log(data.message);
        loadSettings();  // Reload settings
    } catch (error) {
        alert('Error: ' + error.message);
        console.error('Error toggling ADHD mode:', error);
    }
}

async function startFocus() {
    try {
        const response = await fetch('http://localhost:5000/api/focus/start', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        const data = await response.json();
        alert(data.message);
        console.log(data.message);
    } catch (error) {
        alert('Error: ' + error.message);
        console.error('Error starting focus:', error);
    }
}

async function stopFocus() {
    try {
        const response = await fetch('http://localhost:5000/api/focus/stop', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        const data = await response.json();
        alert(data.message);
        console.log(data.message);
    } catch (error) {
        alert('Error: ' + error.message);
        console.error('Error stopping focus:', error);
    }
}

async function register() {
    const email = document.getElementById('register-email').value;
    const password = document.getElementById('register-password').value;
    if (!email || !password) {
        alert('Please enter email and password.');
        return;
    }
    try {
        const response = await fetch('http://localhost:5000/register', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email, password })
        });
        const data = await response.json();
        alert(data.message || data.error);
        if (response.ok) {
            closeAuthModal();
        }
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

async function login() {
    const email = document.getElementById('login-email').value;
    const password = document.getElementById('login-password').value;
    if (!email || !password) {
        alert('Please enter email and password.');
        return;
    }
    try {
        const response = await fetch('http://localhost:5000/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email, password })
        });
        const data = await response.json();
        if (response.ok) {
            alert(data.message);
            closeAuthModal();
            loadSettings();  // Load user settings
            // Change navbar button to logout
            const navBtn = document.querySelector('nav button');
            navBtn.textContent = 'Logout';
            navBtn.onclick = logout;
        } else {
            alert(data.error);
        }
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

async function logout() {
    try {
        const response = await fetch('http://localhost:5000/logout', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        const data = await response.json();
        alert(data.message);
        document.getElementById('logout-btn').style.display = 'none';
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

function loginGoogle() {
    window.location.href = 'http://localhost:5000/login/google';
}

async function loadSettings() {
    try {
        const response = await fetch('http://localhost:5000/api/adaptive/settings');
        if (response.ok) {
            const settings = await response.json();
            if (settings.dyslexia) {
                document.body.classList.add("dyslexia-mode");
            } else {
                document.body.classList.remove("dyslexia-mode");
            }
            if (settings.adhd) {
                document.body.classList.add("adhd-mode");
            } else {
                document.body.classList.remove("adhd-mode");
            }
        }
    } catch (error) {
        console.error('Error loading settings:', error);
    }
}

// Load settings on page load
window.onload = loadSettings;

function openTab(evt, tabName) {
    var i, tabcontent, tablinks;
    tabcontent = document.getElementsByClassName("tabcontent");
    for (i = 0; i < tabcontent.length; i++) {
        tabcontent[i].style.display = "none";
    }
    tablinks = document.getElementsByClassName("tablinks");
    for (i = 0; i < tablinks.length; i++) {
        tablinks[i].className = tablinks[i].className.replace(" active", "");
    }
    document.getElementById(tabName).style.display = "block";
    if (evt) evt.currentTarget.className += " active";
}

function openAuthModal() {
    document.getElementById('auth-modal').style.display = 'block';
    openTab(null, 'Login');  // Default to Login
}

function closeAuthModal() {
    document.getElementById('auth-modal').style.display = 'none';
}

async function simplifyText() {
    const text = document.getElementById('text-input').value;
    if (!text.trim()) {
        alert('Please enter some text to simplify.');
        return;
    }
    try {
        const response = await fetch('http://localhost:5000/api/simplify', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text })
        });
        const data = await response.json();
        if (response.ok) {
            document.getElementById('simplified-output').innerHTML = data.simplified_text;
        } else {
            alert(data.error || 'Error simplifying text.');
        }
    } catch (error) {
        alert('Error: ' + error.message);
        console.error('Error simplifying text:', error);
    }
}