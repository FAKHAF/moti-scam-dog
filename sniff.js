// The same maths as moti.py, using the word counts Python learned (data.js).
function sniff(text, clean) {
  const C = MOTI.count, map = { 0: 'o', 1: 'i', 3: 'e', 4: 'a', 5: 's', 7: 't', '@': 'a', $: 's' }, vocab = new Set([...Object.keys(C.scam), ...Object.keys(C.safe)]), sum = k => Object.values(C[k]).reduce((a, b) => a + b, 0), S = sum('scam'), H = sum('safe');
  const words = (text.toLowerCase().match(/[a-z0-9@$]+/g) || []).map(w => clean && /[a-z]/.test(w) ? w.replace(/[013457@$]/g, c => map[c]) : w).map(w => { if (!vocab.has(w)) return [w, 0]; const c = k => Object.hasOwn(C[k], w) ? C[k][w] : 0; return [w, Math.log(((c('scam') + 1) / (S + vocab.size)) / ((c('safe') + 1) / (H + vocab.size)))]; });
  return { words, score: 1 / (1 + Math.exp(-words.reduce((a, x) => a + x[1], 0))) };
}
