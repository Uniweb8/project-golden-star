"""Generate Pure B&W A4 Official Website & Architecture Keepsake PDF (Article 29, 30, 31)."""
import os
from playwright.sync_api import sync_playwright

OUT_PDF = r"C:\Users\HP\.gemini\antigravity\scratch\Project-Golden-Star\workspace\private_keepsake\BharatLens_Website_Master_Backup.pdf"
os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><style>
  @page { size: A4; margin: 18mm 16mm; }
  body { font-family: 'Segoe UI', Arial, sans-serif; color: #111; line-height: 1.5; font-size: 10.5pt; }
  h1 { font-size: 18pt; border-bottom: 2px solid #000; padding-bottom: 6px; margin-bottom: 6px; }
  h2 { font-size: 13pt; margin-top: 16px; margin-bottom: 6px; border-bottom: 1px solid #444; padding-bottom: 3px; }
  p { margin: 5px 0; }
  table { width: 100%; border-collapse: collapse; margin: 8px 0 12px; font-size: 9.8pt; }
  th, td { border: 1px solid #333; padding: 6px 8px; text-align: left; }
  th { background: #EFEFEF; font-weight: 700; }
  ul { margin: 4px 0 10px 18px; }
  .foot { margin-top: 18px; border-top: 1px solid #000; padding-top: 6px; font-size: 9pt; color: #333; }
</style></head><body>
  <h1>BHARAT LENS — OFFICIAL WEBSITE MASTER BACKUP</h1>
  <p><strong>Project Golden Star (5th Combined Platform)</strong> | Generated: 24 Dec 2026 | Sovereign Owner: <strong>Umang Kumar (Administrative Authority)</strong></p>

  <h2>1. Domain & Registrar Configuration</h2>
  <table>
    <tr><th>Field</th><th>Verified Detail</th></tr>
    <tr><td>Official Domain</td><td><strong>https://bharatlenshq.com</strong> (www.bharatlenshq.com)</td></tr>
    <tr><td>Registrar</td><td>Hostinger India (hpanel.hostinger.com)</td></tr>
    <tr><td>Registration Period</td><td>1 Year (24 Dec 2026 – 24 Dec 2027) | Paid: ₹1,081.40 incl. GST</td></tr>
    <tr><td>Auto-Renewal Status</td><td><strong>OFF</strong> (Zero automatic charges; renewal manual only on Administrative Authority order)</td></tr>
    <tr><td>Domain Privacy (WHOIS)</td><td><strong>Enabled (₹0 Free)</strong> — Owner personal details hidden from public internet</td></tr>
  </table>

  <h2>2. Free Global Hosting, Repository & DNS Records (₹0/Year Hosting)</h2>
  <table>
    <tr><th>Component</th><th>Exact Value</th></tr>
    <tr><td>Hosting &amp; CDN</td><td>GitHub Pages + Cloudflare Free Plan (₹0/yr — Unlimited CDN, DDoS Shield &amp; Universal SSL)</td></tr>
    <tr><td>Cloudflare Nameservers</td><td><strong>carlane.ns.cloudflare.com</strong> &amp; <strong>ruben.ns.cloudflare.com</strong></td></tr>
    <tr><td>3 Active Dept. Emails (₹0)</td><td><strong>contact@bharatlenshq.com</strong> | <strong>legal@bharatlenshq.com</strong> | <strong>partnerships@bharatlenshq.com</strong> (Cloudflare Email Routing → Private Gmail)</td></tr>
    <tr><td>Source Repository</td><td>https://github.com/Uniweb8/bharatlens-web (Local: C:\Users\HP\.gemini\antigravity\scratch\BharatLens-Web)</td></tr>
    <tr><td>DNS A Records (@)</td><td>185.199.108.153 | 185.199.109.153 | 185.199.110.153 | 185.199.111.153</td></tr>
    <tr><td>DNS CNAME (www)</td><td>uniweb8.github.io</td></tr>
    <tr><td>Admin Panel URL</td><td><strong>https://bharatlenshq.com/admin/</strong> (Local SHA-256 passcode, zero hardcoded secrets)</td></tr>
    <tr><td>SEO Indexing Files</td><td>https://bharatlenshq.com/sitemap.xml &amp; https://bharatlenshq.com/robots.txt</td></tr>
  </table>

  <h2>3. Governance, Security, Copyright & Year-1 Recovery Mandates</h2>
  <ul>
    <li><strong>Article 29 (5th Combined Platform):</strong> Minimum 2 deep-dive analytical articles/day (Wikipedia depth + The Hindu editorial rigor), Series Hubs, Live Polls, and Admin Panel regulated exclusively by Administrative Authority.</li>
    <li><strong>Article 30 (Copyright &amp; IP Protection):</strong> All content protected under the Indian Copyright Act, 1957 &amp; DMCA. Mandatory notice: <em>© 2026 Bharat Lens HQ (bharatlenshq.com). All Rights Reserved.</em></li>
    <li><strong>Article 31 (Cybersecurity &amp; Zero-Email-Leak):</strong> Master login email must NEVER appear in public HTML/JS/bios. Public contact strictly via departmental aliases: <strong>contact@bharatlenshq.com</strong>, <strong>legal@bharatlenshq.com</strong>, <strong>partnerships@bharatlenshq.com</strong> (free Cloudflare Email Routing).</li>
    <li><strong>Article 4 &amp; 17 (Year-1 Capital Recovery):</strong> Track 100% recovery of ₹15,000 Year-1 budget across all 5 platforms (Website AdSense + YouTube + FB/IG + X). Zero unauthorized billing ever.</li>
  </ul>

  <div class="foot">
    © 2026 Bharat Lens HQ (bharatlenshq.com). All Rights Reserved. Private Keepsake Document — Keep Offline / Google Drive. Never upload credentials or passwords to public repositories.
  </div>
</body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page()
    page.set_content(HTML, wait_until="networkidle")
    page.pdf(path=OUT_PDF, format="A4", print_background=True)
    b.close()
print(f"WEBSITE_KEEPSAKE_PDF_READY: {OUT_PDF} ({os.path.getsize(OUT_PDF)//1024} KB)")
