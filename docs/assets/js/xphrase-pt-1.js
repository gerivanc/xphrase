/* pt-BR labels for the shared XPhrase engine (the engine itself stays byte-identical to the Python one) */
function ptStrength(s) {
    return ({ 'good': 'boa', 'strong': 'forte' })[s] ||
        s.replace('weak - memorable motto, not a password', 'fraca - lema memorável, não uma senha')
         .replace('fair - only behind rate limiting / 2FA', 'razoável - só com limite de tentativas / 2FA')
         .replace('excellent - master-password grade', 'excelente - nível de senha mestra');
}
function ptTime(s) {
    return s.replace('less than a second', 'menos de um segundo').replace(/\byears\b/, 'anos').replace(/\bdays\b/, 'dias')
            .replace(/\bhours\b/, 'horas').replace(/\bminutes\b/, 'minutos').replace(/\bseconds\b/, 'segundos');
}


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

        // ------------------------------------------------------------------
        // XPhrase v2 - meaningful phrases (engine in xphrase-engine.js)
        // ------------------------------------------------------------------
        const LANG_LABEL = { pt: 'PT', en: 'EN', de: 'DE' };

        function render(output, entropyFill, entropyText) {
            const lang = document.getElementById('langSelect').value;
            const style = document.getElementById('styleSelect').value;
            const sentences = parseInt(document.getElementById('sentenceCount').value, 10);
            const ascii = document.getElementById('asciiOnly').checked;
            let count = parseInt(document.getElementById('phraseCount').value, 10);
            if (!(count >= 1 && count <= 10)) { count = 1; document.getElementById('phraseCount').value = 1; }

            const lines = [];
            let bits = 0;
            if (lang === 'all') {
                for (let i = 0; i < count; i++) {
                    const t = XPhrase.translate();
                    ['pt', 'en', 'de'].forEach(function (l) {
                        lines.push(LANG_LABEL[l] + '  ' + (ascii ? XPhrase.toAscii(t[l]) : t[l]));
                    });
                    if (i < count - 1) { lines.push(''); }
                }
                bits = XPhrase.bitsPerSentence;
            } else {
                for (let i = 0; i < count; i++) {
                    const r = XPhrase.generate({ lang: lang, style: style, sentences: sentences, ascii: ascii });
                    lines.push((count > 1 ? (i + 1) + '. ' : '') + r.text);
                    bits = Math.max(bits, r.entropyBits);
                }
            }

            output.style.textAlign = (count > 1 || lang === 'all') ? 'left' : 'center';
            output.textContent = lines.join('\n');

            const combos = Math.pow(2, bits);
            entropyFill.style.width = Math.min(100, bits / 100 * 100) + '%';
            entropyText.textContent =
                'Entropia: ' + bits.toFixed(1).replace('.', ',') + ' bits — ' + ptStrength(XPhrase.strengthLabel(bits)) +
                (lang === 'all' ? ' (por frase)' : '') + '\n' +
                'Ataque offline (10 bilhões de tentativas/s): ' + ptTime(XPhrase.humanizeSeconds(combos / 1e10)) + '\n' +
                'Espaço de frases: ' + XPhrase.total.toLocaleString('pt-BR') +
                ' frases gramaticais por idioma · CSPRNG: crypto.getRandomValues()';
        }

        document.addEventListener('DOMContentLoaded', function() {
            createMatrix();

            const generateBtn = document.getElementById('generateBtn');
            const generatedOutput = document.getElementById('generatedOutput');
            const entropyFill = document.getElementById('entropyFill');
            const entropyText = document.getElementById('entropyText');
            const copyBtn = document.getElementById('copyBtn');
            const styleSelect = document.getElementById('styleSelect');
            const langSelect = document.getElementById('langSelect');
            const sentenceCount = document.getElementById('sentenceCount');

            // "PT + EN + DE" shows translations, so style/sentences do not apply there.
            langSelect.addEventListener('change', function() {
                const all = this.value === 'all';
                styleSelect.disabled = all;
                sentenceCount.disabled = all;
            });

            generateBtn.addEventListener('click', function() {
                render(generatedOutput, entropyFill, entropyText);
            });

            copyBtn.addEventListener('click', function() {
                const textToCopy = generatedOutput.textContent;
                function done() {
                    const originalText = copyBtn.textContent;
                    copyBtn.textContent = 'COPIADO!';
                    setTimeout(function() { copyBtn.textContent = originalText; }, 2000);
                }
                navigator.clipboard.writeText(textToCopy).then(done).catch(function() {
                    const textArea = document.createElement('textarea');
                    textArea.value = textToCopy;
                    document.body.appendChild(textArea);
                    textArea.select();
                    document.execCommand('copy');
                    document.body.removeChild(textArea);
                    done();
                });
            });

            // Generate initial phrase
            render(generatedOutput, entropyFill, entropyText);

            // Responsive matrix on window resize
            window.addEventListener('resize', function() {
                createMatrix();
            });
        });
    
