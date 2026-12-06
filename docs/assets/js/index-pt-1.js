		// Cosmetic "hacker" effect matching the page's theme (matrix rain, glitch title, etc.).
		// This is NOT a real security control: disabling right-click/devtools shortcuts is
		// trivially bypassed (disable JS, use the browser menu, view source via curl, etc.)
		// and provides no actual protection for the page's static content.
		document.addEventListener('contextmenu', function(e) {
			e.preventDefault();
			showSecurityAlert();
		});
		
		document.addEventListener('keydown', function(e) {
			// Disable F12
			if(e.key === 'F12') {
				e.preventDefault();
				showSecurityAlert();
			}
			
			// Disable Ctrl+Shift+I, Ctrl+Shift+C, Ctrl+U
			if(e.ctrlKey && e.shiftKey && (e.key === 'I' || e.key === 'C')) {
				e.preventDefault();
				showSecurityAlert();
			}
			
			if(e.ctrlKey && e.key === 'u') {
				e.preventDefault();
				showSecurityAlert();
			}
		});
		
		function showSecurityAlert() {
			const overlay = document.getElementById('securityOverlay');
			overlay.style.display = 'flex';
			
			setTimeout(function() {
				overlay.style.display = 'none';
			}, 2000);
		}
		
		// Matrix-style background animation
		function createMatrix() {
			const matrixBg = document.getElementById('matrixBg');
			const chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:,.<>?~';
			const fontSize = 14;
			const columns = Math.floor(window.innerWidth / fontSize);
			
			// Clear existing matrix characters
			matrixBg.innerHTML = '';
			
			for (let i = 0; i < columns; i++) {
				const char = document.createElement('div');
				char.className = 'matrix-char';
				char.textContent = chars.charAt(Math.floor(Math.random() * chars.length));
				char.style.left = (i * fontSize) + 'px';
				char.style.animationDuration = (Math.random() * 5 + 3) + 's';
				char.style.animationDelay = (Math.random() * 2) + 's';
				matrixBg.appendChild(char);
			}
		}

		// Example phrases - real XPhrase v2 engine (xphrase-engine.js)
		const DEMO_LANGS = ['pt', 'en', 'de'];
		let demoTurn = 0;
		function generatePhrase() {
			const lang = DEMO_LANGS[demoTurn++ % DEMO_LANGS.length];
			return XPhrase.generate({ lang: lang }).text;
		}

		// Create floating particles for the LIVE DEMON button
		function createParticles() {
			const button = document.getElementById('liveDemonBtn');
			if (!button) return;
			
			// Create multiple particles
			for (let i = 0; i < 8; i++) {
				const particle = document.createElement('div');
				particle.className = 'particle';
				
				// Random position around the button
				const tx = (Math.random() - 0.5) * 100;
				const ty = (Math.random() - 0.5) * 100;
				particle.style.setProperty('--tx', `${tx}px`);
				particle.style.setProperty('--ty', `${ty}px`);
				
				// Random delay
				particle.style.animationDelay = `${Math.random() * 3}s`;
				
				button.appendChild(particle);
			}
		}
		
		// Initialize the page - Corrected function
		document.addEventListener('DOMContentLoaded', function() {
			createMatrix();
			createParticles();
			
			const generateBtn = document.getElementById('generateBtn');
			const exampleOutput = document.getElementById('exampleOutput');
			
			// Generate initial phrase
			exampleOutput.textContent = generatePhrase();
			
			// Event listener for the button
			generateBtn.addEventListener('click', function() {
				exampleOutput.textContent = generatePhrase();
			});
			
			// Generate a new phrase every 5 seconds
			setInterval(function() {
				exampleOutput.textContent = generatePhrase();
			}, 5000);
		});

		// Responsive matrix on window resize
		window.addEventListener('resize', function() {
			createMatrix();
		});
    
