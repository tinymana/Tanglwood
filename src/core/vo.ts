/** Recorded lines are named by their text, ignoring case and punctuation, so a line and its recording cannot drift apart. */
export const voKey = (t: string) => { let x = 0x811c9dc5; for (const ch of t.toLowerCase().replace(/[^a-z0-9]/g, '')) x = Math.imul(x ^ ch.charCodeAt(0), 0x01000193) >>> 0; return x.toString(16).padStart(8, '0'); };
