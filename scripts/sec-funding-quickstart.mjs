/**
 * Quickstart: Fetch newly funded US operating startups from SEC EDGAR Form D
 * (excluding VC / hedge / private equity funds) using zero dependencies (Node 18+).
 *
 * Usage:
 *   APIFY_API_TOKEN=apify_api_xxx node scripts/sec-funding-quickstart.mjs
 */

const token = process.env.APIFY_API_TOKEN;
if (!token) {
  console.error('Missing APIFY_API_TOKEN. Get a free token ($5/mo credit) at https://console.apify.com/settings/integrations');
  process.exit(1);
}

const endpoint = `https://api.apify.com/v2/acts/kidmankin~sec-edgar-funding-scraper/run-sync-get-dataset-items?token=${encodeURIComponent(token)}`;

const input = {
  daysBack: 7,
  excludeFunds: true,
  industries: ['Technology'],
  minOfferingAmount: 500000,
  maxFilings: 25,
};

const res = await fetch(endpoint, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(input),
});

if (!res.ok) {
  console.error('Apify API error:', res.status, await res.text());
  process.exit(1);
}

const filings = await res.json();
console.log(`Found ${filings.length} newly funded US tech operating startups:\n`);

for (const f of filings.slice(0, 10)) {
  const amount = f.totalOfferingAmount ? `$${Number(f.totalOfferingAmount).toLocaleString()}` : (f.offeringAmountRaw || 'N/A');
  const execs = (f.executiveNames || []).slice(0, 2).join(', ') || 'N/A';
  console.log(`- [${f.filingDate}] ${f.entityName} (${f.state || 'US'}) | Offering: ${amount} | Execs: ${execs}`);
}
