/*
 * XPhrase Generation v2.0.0 - grammar engine for the web version.
 * Mirror of src/xphrase/grammar.py. The lexicons and frames come from
 * xphrase-data.js, generated from the Python sources by tools/build_web_data.py,
 * so the CLI and the web page always produce exactly the same sentences.
 *
 * Randomness: crypto.getRandomValues() with rejection sampling (no modulo bias).
 */
(function (root) {
    'use strict';

    var DATA = root.XPHRASE_DATA;
    if (!DATA) { throw new Error('xphrase-data.js must be loaded before xphrase-engine.js'); }

    var FRAMES = DATA.frames, SLOT_ORDER = DATA.slotOrder, LEX = DATA.lexicons;
    var LANGUAGES = ['pt', 'en', 'de'];
    var SPECIALS = DATA.specialCharacters, DIGITS = '0123456789';

    // ---------------------------------------------------------------- combinatorics
    function frameSize(frame) {
        return SLOT_ORDER[frame.type].reduce(function (acc, slot) {
            return acc * frame.slots[slot].length;
        }, 1);
    }
    var FRAME_SIZES = FRAMES.map(frameSize);
    var TOTAL = FRAME_SIZES.reduce(function (a, b) { return a + b; }, 0);
    var SEPARATOR_OPTIONS = 2 * SPECIALS.length * DIGITS.length;

    function decode(index) {
        if (!(index >= 0 && index < TOTAL)) { throw new RangeError('index out of range'); }
        for (var f = 0; f < FRAMES.length; f++) {
            if (index < FRAME_SIZES[f]) {
                var frame = FRAMES[f], choice = {}, order = SLOT_ORDER[frame.type];
                for (var s = order.length - 1; s >= 0; s--) {
                    var pool = frame.slots[order[s]];
                    choice[order[s]] = pool[index % pool.length];
                    index = Math.floor(index / pool.length);
                }
                return { frame: frame, choice: choice };
            }
            index -= FRAME_SIZES[f];
        }
        throw new Error('unreachable');
    }

    function encode(frameId, choice) {
        var offset = 0;
        for (var f = 0; f < FRAMES.length; f++) {
            var frame = FRAMES[f];
            if (frame.id === frameId) {
                var index = 0;
                SLOT_ORDER[frame.type].forEach(function (slot) {
                    var pool = frame.slots[slot];
                    var value = choice[slot] === undefined ? null : choice[slot];
                    index = index * pool.length + pool.indexOf(value);
                });
                return offset + index;
            }
            offset += FRAME_SIZES[f];
        }
        throw new Error('unknown frame ' + frameId);
    }

    // ---------------------------------------------------------------- realizers
    function join(parts) { return parts.filter(function (p) { return p; }).join(' '); }
    function finish(text) { return text.charAt(0).toUpperCase() + text.slice(1) + '.'; }
    function objNp(obj) { return obj.np !== undefined ? obj.np : obj.n; }

    function realizeEn(type, c) {
        var L = LEX.en;
        if (type === 'svo') {
            var v = L.verbs[c.verb];
            var vp = { present: v[0], future: 'will ' + v[1], can: 'can ' + v[1] }[c.tense];
            var obj = L.objects[c.obj];
            var o = c.adj ? join([L.adjectives[c.adj], obj.n]) : objNp(obj);
            return join([L.nouns[c.subj], vp, o, c.end ? L.ends[c.end] : null]);
        }
        if (type === 'maxim') {
            var x = L.nouns[c.x], y = L.nouns[c.y];
            return {
                key: x + ' is the key to ' + y,
                without: 'without ' + x + ' there is no ' + y,
                where: 'where there is ' + x + ', there is ' + y
            }[c.form];
        }
        if (type === 'begins') {
            return join(['every', c.adj ? L.adjectives[c.adj] : null, L.z[c.z], 'begins with', L.w[c.w]]);
        }
        if (type === 'thanks') {
            return join(['thanks to ' + L.nouns[c.x] + ',', L.who[c.who], 'can', L.acts[c.act],
                         c.how ? L.hows[c.how] : null]);
        }
        if (type === 'barrier') {
            return 'thanks to ' + L.nouns[c.x] + ', ' + L.barriers[c.y] + ' is no longer a barrier';
        }
        throw new Error(type);
    }

    var PT_DE = { o: 'do', a: 'da' }, PT_A = { o: 'ao', a: 'à' };

    function realizePt(type, c) {
        var L = LEX.pt, n, adj, form;
        if (type === 'svo') {
            n = L.nouns[c.subj];
            var v = L.verbs[c.verb];
            var vp = { present: v[0], future: 'vai ' + v[1], can: 'pode ' + v[1] }[c.tense];
            var obj = L.objects[c.obj], o;
            if (c.adj) {
                adj = L.adjectives[c.adj];
                form = adj[obj.g + 'p'];
                o = adj.pos === 'pre' ? join([form, obj.n]) : join([obj.n, form]);
            } else {
                o = objNp(obj);
            }
            return join([n[0], n[1], vp, o, c.end ? L.ends[c.end] : null]);
        }
        if (type === 'maxim') {
            var x = L.nouns[c.x], y = L.nouns[c.y];
            return {
                key: x[0] + ' ' + x[1] + ' é a chave ' + PT_DE[y[0]] + ' ' + y[1],
                without: 'sem ' + x[1] + ' não há ' + y[1],
                where: 'onde há ' + x[1] + ', há ' + y[1]
            }[c.form];
        }
        if (type === 'begins') {
            var z = L.z[c.z], np = z.n;
            if (c.adj) {
                adj = L.adjectives[c.adj];
                form = adj[z.g + 's'];
                np = adj.pos === 'pre' ? join([form, z.n]) : join([z.n, form]);
            }
            return join([z.g === 'm' ? 'todo' : 'toda', np, 'começa com', L.w[c.w]]);
        }
        if (type === 'thanks') {
            n = L.nouns[c.x];
            return join(['graças ' + PT_A[n[0]] + ' ' + n[1] + ',', L.who[c.who], 'podem',
                         L.acts[c.act], c.how ? L.hows[c.how] : null]);
        }
        if (type === 'barrier') {
            n = L.nouns[c.x];
            var b = L.barriers[c.y];
            return 'graças ' + PT_A[n[0]] + ' ' + n[1] + ', ' + b[0] + ' ' + b[1] + ' já não é uma barreira';
        }
        throw new Error(type);
    }

    var DE_GENDER = { der: 'm', die: 'f', das: 'n' };
    var DE_GEN_ART = { m: 'des', f: 'der', n: 'des' };
    var DE_ZU = { m: 'zum', f: 'zur', n: 'zum' };
    var DE_KEIN = { m: 'keinen', f: 'keine', n: 'kein' };
    var DE_JEDER = { m: 'jeder', f: 'jede', n: 'jedes' };

    function deNoun(e) {
        return { art: e[0], nom: e[1], gen: e.length > 2 ? e[2] : e[1], g: DE_GENDER[e[0]] };
    }

    function realizeDe(type, c) {
        var L = LEX.de, n;
        if (type === 'svo') {
            n = deNoun(L.nouns[c.subj]);
            var v = L.verbs[c.verb], obj = L.objects[c.obj], o, definite;
            if (c.adj) { o = join([L.adjectives[c.adj], obj.n]); definite = false; }
            else { o = objNp(obj); definite = !!obj.def; }
            var end = c.end ? L.ends[c.end] : null;
            var middle = definite ? [o, end] : [end, o];
            if (c.tense === 'present') {
                return join([n.art, n.nom, v[0]].concat(middle, [v.length > 2 ? v[2] : null]));
            }
            return join([n.art, n.nom, c.tense === 'future' ? 'wird' : 'kann'].concat(middle, [v[1]]));
        }
        if (type === 'maxim') {
            var x = deNoun(L.nouns[c.x]), y = deNoun(L.nouns[c.y]);
            return {
                key: x.nom + ' ist der Schlüssel ' + DE_ZU[y.g] + ' ' + y.nom,
                without: 'ohne ' + x.nom + ' gibt es ' + DE_KEIN[y.g] + ' ' + y.nom,
                where: 'wo ' + x.nom + ' ist, ist auch ' + y.nom
            }[c.form];
        }
        if (type === 'begins') {
            var z = L.z[c.z];
            return join([DE_JEDER[z.g], c.adj ? L.adjectives[c.adj] : null, z.n, 'beginnt mit', L.w[c.w]]);
        }
        if (type === 'thanks') {
            n = deNoun(L.nouns[c.x]);
            return join(['dank', DE_GEN_ART[n.g], n.gen, 'können', L.who[c.who],
                         c.how ? L.hows[c.how] : null, L.acts[c.act]]);
        }
        if (type === 'barrier') {
            n = deNoun(L.nouns[c.x]);
            var b = L.barriers[c.y];
            return 'dank ' + DE_GEN_ART[n.g] + ' ' + n.gen + ' ist ' + b[0] + ' ' + b[1] + ' keine Barriere mehr';
        }
        throw new Error(type);
    }

    var REALIZERS = { en: realizeEn, pt: realizePt, de: realizeDe };

    function realize(index, lang) {
        var d = decode(index);
        return finish(REALIZERS[lang](d.frame.type, d.choice));
    }

    // ---------------------------------------------------------------- randomness
    var cryptoObj = root.crypto || (typeof require === 'function' ? require('crypto').webcrypto : null);

    function randBelow(n) {
        // Uniform integer in [0, n) without modulo bias (n < 2^32).
        var limit = Math.floor(4294967296 / n) * n, buf = new Uint32Array(1);
        do { cryptoObj.getRandomValues(buf); } while (buf[0] >= limit);
        return buf[0] % n;
    }

    // ---------------------------------------------------------------- helpers
    var GERMAN_ASCII = { 'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'Ä': 'Ae', 'Ö': 'Oe', 'Ü': 'Ue', 'ß': 'ss' };

    function toAscii(text) {
        return text.replace(/[äöüÄÖÜß]/g, function (ch) { return GERMAN_ASCII[ch]; })
                   .normalize('NFKD').replace(/[̀-ͯ]/g, '');
    }

    function tokenize(sentence) {
        return sentence.split(/\s+/).map(function (w) { return w.replace(/^[.,]+|[.,]+$/g, ''); })
                       .filter(function (w) { return w; });
    }

    function separator() {
        var s = SPECIALS.charAt(randBelow(SPECIALS.length)), d = DIGITS.charAt(randBelow(10));
        return randBelow(2) === 0 ? s + d : d + s;
    }

    function generate(options) {
        options = options || {};
        var lang = options.lang || 'pt', style = options.style || 'natural';
        var count = options.sentences || 1, langs = [], parts = [];
        for (var i = 0; i < count; i++) {
            var chosen = lang === 'mix' ? LANGUAGES[randBelow(3)] : lang;
            var text = realize(randBelow(TOTAL), chosen);
            if (options.ascii) { text = toAscii(text); }
            langs.push(chosen);
            parts.push(text);
        }
        var bits = count * Math.log2(TOTAL) + (lang === 'mix' ? count * Math.log2(3) : 0);
        var out;
        if (style === 'natural') {
            out = parts.join(' ');
        } else {
            var words = [].concat.apply([], parts.map(tokenize)), pieces = [];
            words.forEach(function (w, k) {
                if (k === words.length - 1) { w = w.slice(0, -1) + w.slice(-1).toUpperCase(); }
                pieces.push(w);
                if (k < words.length - 1) { pieces.push(separator()); }
            });
            out = pieces.join('');
            bits += (words.length - 1) * Math.log2(SEPARATOR_OPTIONS);
        }
        return { text: out, sentences: parts, languages: langs, style: style, entropyBits: bits };
    }

    function translate(index) {
        if (index === undefined) { index = randBelow(TOTAL); }
        var out = {};
        LANGUAGES.forEach(function (l) { out[l] = realize(index, l); });
        return out;
    }

    function humanizeSeconds(seconds) {
        var units = [['years', 31557600], ['days', 86400], ['hours', 3600], ['minutes', 60], ['seconds', 1]];
        if (seconds < 1) { return 'less than a second'; }
        for (var i = 0; i < units.length; i++) {
            if (seconds >= units[i][1]) {
                var v = seconds / units[i][1];
                if (units[i][0] === 'years' && v >= 1e6) { return v.toExponential(1) + ' years'; }
                return (Math.round(v * 10) / 10).toLocaleString('en-US') + ' ' + units[i][0];
            }
        }
        return Math.round(seconds) + ' seconds';
    }

    function strengthLabel(bits) {
        if (bits < 28) { return 'weak - memorable motto, not a password'; }
        if (bits < 50) { return 'fair - only behind rate limiting / 2FA'; }
        if (bits < 64) { return 'good'; }
        if (bits < 80) { return 'strong'; }
        return 'excellent - master-password grade';
    }

    root.XPhrase = {
        version: DATA.version,
        total: TOTAL,
        bitsPerSentence: Math.log2(TOTAL),
        frames: FRAMES,
        frameSizes: FRAME_SIZES,
        decode: decode,
        encode: encode,
        realize: realize,
        generate: generate,
        translate: translate,
        toAscii: toAscii,
        humanizeSeconds: humanizeSeconds,
        strengthLabel: strengthLabel
    };
})(typeof window !== 'undefined' ? window : globalThis);
