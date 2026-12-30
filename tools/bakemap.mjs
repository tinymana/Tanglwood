// Bakes src/data/map.json: Albers-projected state outlines (US Census via us-atlas) + authored places.
import fs from 'fs'; import { feature, mesh } from 'topojson-client'; import { geoPath, geoAlbersUsa } from 'd3-geo';
const us = JSON.parse(fs.readFileSync('node_modules/us-atlas/states-10m.json')); const W = 1000, H = 620;
const proj = geoAlbersUsa().scale(1300).translate([W / 2, H / 2]); const path = geoPath(proj).digits(0);
const skip = new Set(['02', '15', '72', '78', '60', '66', '69']);
const thin = d => { let last = null; return d.replace(/([ML])(-?\d+),(-?\d+)/g, (m, c, x, y) => { x = +x; y = +y; if (c === 'M') { last = [x, y]; return m; } if (Math.hypot(x - last[0], y - last[1]) < 3) return ''; last = [x, y]; return m; }).replace(/M-?\d+,-?\d+(L-?\d+,-?\d+)?Z/g, ''); };
const states = feature(us, us.objects.states).features.filter(f => !skip.has(f.id)).map(f => ({ n: f.properties.name, d: thin(path(f)) }));
const keep = { ...us.objects.states, geometries: us.objects.states.geometries.filter(g => !skip.has(g.id)) };
const borders = thin(path(mesh(us, keep, (a, b) => a !== b))), coast = thin(path(mesh(us, keep, (a, b) => a === b)));
const places = fs.readFileSync('src/data/places.txt', 'utf8').split('\n').filter(l => l && l[0] !== '#').map(l => { const [id, name, st, lat, lon, type, biome] = l.split('|'); const [x, y] = proj([+lon, +lat]); return { id, name, st, lat: +lat, lon: +lon, x: +x.toFixed(1), y: +y.toFixed(1), type, biome }; });
const P = Object.fromEntries(places.map(p => [p.id, p])); const rad = Math.PI / 180;
const roads = fs.readFileSync('src/data/roads.txt', 'utf8').split('\n').filter(Boolean).map(l => { const [a, b, r] = l.split(' '); const A = P[a], B = P[b]; if (!A || !B) throw l; const h = Math.sin((B.lat - A.lat) * rad / 2) ** 2 + Math.cos(A.lat * rad) * Math.cos(B.lat * rad) * Math.sin((B.lon - A.lon) * rad / 2) ** 2; return { a, b, road: r || 'Base Rd', miles: Math.round(7917.6 * Math.asin(Math.sqrt(h)) * 1.19) }; });
fs.writeFileSync('src/data/map.json', JSON.stringify({ w: W, h: H, states, borders, coast, places, roads })); console.log(places.length, 'places', roads.length, 'roads', fs.statSync('src/data/map.json').size);
