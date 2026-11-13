// Haraj API quickstart. Node 18+ (built-in fetch), no dependencies.
//   RAPIDAPI_KEY=... node quickstart.mjs كامري الرياض

const HOST = 'haraj2.p.rapidapi.com';

async function get(path, params = {}) {
  const url = new URL(`https://${HOST}${path}`);
  for (const [key, value] of Object.entries(params)) {
    if (value != null) url.searchParams.set(key, value);
  }
  const res = await fetch(url, {
    headers: { 'x-rapidapi-host': HOST, 'x-rapidapi-key': process.env.RAPIDAPI_KEY },
  });
  if (!res.ok) throw new Error(`Haraj API ${res.status}: ${await res.text()}`);
  return (await res.json()).data;
}

const query = process.argv[2] ?? 'كامري';
const city = process.argv[3] ?? 'الرياض';

const { listings } = await get('/search', { query, city, sort: 'newest', limit: 20 });
console.log(`${listings.length} listings for ${query} in ${city}`);
for (const listing of listings) {
  // input_price is the text the seller typed: often missing, sometimes "35" for 35,000.
  const price = listing.price?.input_price;
  const shown = price && Number(price) >= 1000 ? `${Number(price).toLocaleString('en-US')} SAR` : '-';
  const year = listing.car_info?.model_year ?? '';
  console.log(`${shown.padStart(12)}  ${String(year).padEnd(4)}  ${listing.title.slice(0, 50)}`);
}
