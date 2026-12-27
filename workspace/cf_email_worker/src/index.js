export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const origin = request.headers.get("Origin") || "";
    const allowed = origin === "https://bharatlenshq.com" || origin === "https://www.bharatlenshq.com" || origin.endsWith(".bharatlens-web.pages.dev");
    const corsHeaders = {
      "Access-Control-Allow-Origin": allowed ? origin : "https://bharatlenshq.com",
      "Access-Control-Allow-Methods": "POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
      "Content-Type": "application/json",
    };

    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: corsHeaders });
    }
    if (request.method !== "POST") {
      return new Response(JSON.stringify({ ok: false, error: "Method not allowed" }), { status: 405, headers: corsHeaders });
    }

    // ROUTE 3: AI SUPPORT CHATBOT (/api/chat — Gemini 2.5 Flash, Auto-Language, Encrypted Secret!)
    if (url.pathname.endsWith("/chat")) {
      try {
        const body = await request.json();
        const messages = Array.isArray(body.messages) ? body.messages.slice(-8) : [];
        const userText = String(body.message || "").trim().slice(0, 800);
        if (!userText) {
          return new Response(JSON.stringify({ ok: false, error: "Empty message" }), { status: 400, headers: corsHeaders });
        }
        if (!env.GEMINI_API_KEY) {
          return new Response(JSON.stringify({ ok: false, error: "AI Support is initializing. Please use Grievance Portal." }), { status: 503, headers: corsHeaders });
        }

        const systemPrompt = `You are the official **BharatLens HQ Support Assistant** on https://bharatlenshq.com.
CRITICAL RULES:
1. AUTO-LANGUAGE MATCH: Reply strictly in the EXACT language/script the user writes in — English -> English, Hindi (Devanagari) -> Hindi, Hinglish -> Hinglish, or any other Indian/global language -> that same language!
2. CLEAN POINT-WISE DESIGN: Keep replies concise, warm, structured with short headings and bullet points (- or •). Never write long walls of text.
3. PLATFORM KNOWLEDGE (100% ACCURATE):
   - Brand: BharatLens HQ (https://bharatlenshq.com) — Independent Indian Geopolitics, Economy, Defense, Space & Infrastructure intelligence platform.
   - Store Offers (🔥 Flat 35% OFF Launch Offer active!):
     * ₹5 Starter Edition: "India 2026 Strategic Quick-Sheet" (1-Page Executive Cheat-Sheet covering India's top 8 flagship programs) — https://bharatlenshq.com/#store
     * ₹19 Global Intelligence Dossiers (6-Page Economist-grade PDFs, down from ₹29/₹99): Great Nicobar Mega Port & RBI $700B Forex (#07), Ganga Expressway & Biopharma SHAKTI (#06), IndiaAI Mission ₹65/hr GPUs & Vadhavan Port (#05), Hydrogen Train (#04), etc.
   - 3-Tier Checkout System (Live Razorpay PCI-DSS — ₹0 fee on Bank UPI!):
     1) Very Quick Payment (Default for PDFs): No login, no email needed -> instant Auto-Download + On-Screen Download/View button.
     2) Quick Payment (Name + Email): No registration needed -> Auto-Download + On-Screen button + automatic email from orders@bharatlenshq.com.
     3) Full All-Access Account (Sign In / Register): Required for Hard Copy Prints, Software Kits, Services & Memberships; permanently saves PDFs in My Account -> Digital Library & Orders.
   - Official Support Email: contact@bharatlenshq.com (Mon–Sat, 9 AM – 6 PM IST).
   - Grievance Portal: https://bharatlenshq.com/grievance.html (instant Reference ID BLHQ-GRV-...).
4. GRIEVANCE ESCALATION POWER:
   - If a user reports a payment deduction without download, refund request, missing email, or wants to file a complaint, tell them they can click the **"📝 File Grievance Now"** button right inside this chat (or visit https://bharatlenshq.com/grievance.html) to get an instant Reference ID + automatic email to our support desk.
   - Append the exact token [[OPEN_GRIEVANCE]] at the very end of your message ONLY when the user has a payment/download/refund issue or asks to file a complaint/email support.
5. PRIVACY & OPSEC: NEVER invent or reveal any personal owner name, private Gmail, phone number, or internal keys. Refer only to "BharatLens HQ" and "contact@bharatlenshq.com".`;

        const contents = [];
        for (const m of messages) {
          if (m && m.text) {
            contents.push({ role: m.role === "assistant" ? "model" : "user", parts: [{ text: String(m.text).slice(0, 600) }] });
          }
        }
        contents.push({ role: "user", parts: [{ text: userText }] });

        const gRes = await fetch(
          `https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key=${encodeURIComponent(env.GEMINI_API_KEY)}`,
          {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              system_instruction: { parts: [{ text: systemPrompt }] },
              contents,
              generationConfig: { temperature: 0.4, maxOutputTokens: 450 },
            }),
          }
        );
        const gData = await gRes.json();
        const rawReply = gData?.candidates?.[0]?.content?.parts?.[0]?.text || "";
        if (!rawReply) {
          return new Response(JSON.stringify({ ok: false, error: gData?.error?.message || "No response from AI" }), { status: 502, headers: corsHeaders });
        }
        const suggestGrievance = rawReply.includes("[[OPEN_GRIEVANCE]]");
        const cleanReply = rawReply.replace(/\[\[OPEN_GRIEVANCE\]\]/g, "").trim();
        return new Response(JSON.stringify({ ok: true, reply: cleanReply, suggestGrievance }), { status: 200, headers: corsHeaders });
      } catch (err) {
        return new Response(JSON.stringify({ ok: false, error: String(err && err.message || err) }), { status: 500, headers: corsHeaders });
      }
    }

    // ROUTE 2: GRIEVANCE REDRESSAL PORTAL (/api/submit-grievance)
    if (url.pathname.endsWith("/submit-grievance")) {
      try {
        const b = await request.json();
        const name = String(b.name || "").trim().slice(0, 80);
        const email = String(b.email || "").trim().slice(0, 120);
        const contact = String(b.contact || "Not provided").trim().slice(0, 30);
        const orderId = String(b.orderId || "N/A").trim().slice(0, 80);
        const category = String(b.category || "General Query").trim().slice(0, 60);
        const message = String(b.message || "").trim().slice(0, 2000);
        const screenshotName = String(b.screenshotName || "None").trim().slice(0, 120);
        const screenshotDataUrl = String(b.screenshotDataUrl || "").trim();

        if (name.length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || message.length < 10) {
          return new Response(JSON.stringify({ ok: false, error: "Please provide valid Name, Email, and Query (min 10 characters)." }), { status: 400, headers: corsHeaders });
        }

        const now = new Date();
        const ymd = now.toISOString().slice(0, 10).replace(/-/g, "");
        const rand = Math.random().toString(36).substring(2, 6).toUpperCase();
        const refId = `BLHQ-GRV-${ymd}-${rand}`;

        const userHtml = `
          <div style="font-family:Arial,Helvetica,sans-serif;max-width:600px;margin:0 auto;background:#fff;border:1px solid #e2e8f0;border-radius:12px;overflow:hidden;">
            <div style="background:#0B2545;color:#fff;padding:18px 22px;">
              <div style="font-size:11.5px;letter-spacing:1.4px;color:#FACC15;font-weight:700;">BHARAT LENS HQ • GRIEVANCE REDRESSAL DESK</div>
              <h2 style="margin:6px 0 0;font-size:19px;">Your Grievance Ticket Has Been Registered</h2>
            </div>
            <div style="padding:22px;color:#0F172A;line-height:1.6;">
              <p style="margin-top:0;">Dear ${name},</p>
              <p>We have received your request. Keep your official Reference ID below to track resolution:</p>
              <div style="background:#ECFDF5;border:1.5px solid #10B981;border-radius:8px;padding:14px;text-align:center;margin:16px 0;">
                <div style="font-size:12px;color:#065F46;font-weight:700;">OFFICIAL REFERENCE ID</div>
                <div style="font-size:20px;font-weight:900;color:#0B2545;letter-spacing:1px;margin-top:4px;">${refId}</div>
              </div>
              <table style="width:100%;border-collapse:collapse;font-size:13px;margin:12px 0;">
                <tr><td style="padding:7px;border-bottom:1px solid #e2e8f0;color:#64748B;">Category</td><td style="padding:7px;border-bottom:1px solid #e2e8f0;font-weight:700;">${category}</td></tr>
                <tr><td style="padding:7px;border-bottom:1px solid #e2e8f0;color:#64748B;">Order / Payment ID</td><td style="padding:7px;border-bottom:1px solid #e2e8f0;font-weight:700;">${orderId}</td></tr>
                <tr><td style="padding:7px;border-bottom:1px solid #e2e8f0;color:#64748B;">Resolution SLA</td><td style="padding:7px;border-bottom:1px solid #e2e8f0;font-weight:700;">Within 24–48 Business Hours (Mon–Sat)</td></tr>
              </table>
              <p style="font-size:12.5px;color:#475569;">Our support desk reviews tickets daily and will respond directly to <strong>${email}</strong>.</p>
              <p style="font-size:12px;color:#64748B;border-top:1px solid #e2e8f0;padding-top:10px;">BharatLens HQ Support Desk • contact@bharatlenshq.com • https://bharatlenshq.com</p>
            </div>
          </div>`;
        const userText = `Dear ${name},\n\nYour BharatLens HQ Grievance Ticket is registered.\nReference ID: ${refId}\nCategory: ${category}\nOrder/Payment ID: ${orderId}\nSLA: Within 24-48 Business Hours (Mon-Sat).\n\nBharatLens HQ Support Desk (contact@bharatlenshq.com)`;

        await env.EMAIL.send({
          from: { email: "orders@bharatlenshq.com", name: "BharatLens HQ Grievance Desk" },
          to: email,
          subject: `[${refId}] BharatLens HQ Grievance Ticket Confirmation`,
          html: userHtml,
          text: userText,
        });

        const imgTag = (screenshotDataUrl.startsWith("data:image/") && screenshotDataUrl.length < 1500000)
          ? `<div style="margin-top:14px;"><strong>Attached Screenshot (${screenshotName}):</strong><br/><img src="${screenshotDataUrl}" style="max-width:100%;border:1px solid #cbd5e1;border-radius:8px;margin-top:6px;" /></div>`
          : `<p><strong>Screenshot:</strong> ${screenshotName}</p>`;

        const adminHtml = `
          <div style="font-family:Arial,sans-serif;max-width:650px;padding:18px;border:1px solid #cbd5e1;border-radius:10px;">
            <h2 style="color:#0B2545;margin-top:0;">🚨 New Grievance Ticket: ${refId}</h2>
            <p><strong>Category:</strong> ${category}<br/>
            <strong>Name:</strong> ${name}<br/>
            <strong>Email:</strong> ${email}<br/>
            <strong>Contact:</strong> ${contact}<br/>
            <strong>Order / Payment ID:</strong> ${orderId}</p>
            <div style="background:#F8FAFC;border-left:4px solid #D97706;padding:12px;white-space:pre-wrap;">${message.replace(/</g, "&lt;")}</div>
            ${imgTag}
          </div>`;

        await env.EMAIL.send({
          from: { email: "orders@bharatlenshq.com", name: "BharatLens HQ Grievance Alert" },
          to: "adityarajput07delhi@gmail.com",
          subject: `[GRIEVANCE ${refId}] ${category} — ${email}`,
          html: adminHtml,
          text: `NEW GRIEVANCE ${refId}\nCategory: ${category}\nName: ${name}\nEmail: ${email}\nContact: ${contact}\nOrder ID: ${orderId}\nScreenshot: ${screenshotName}\n\nMessage:\n${message}`,
        });

        return new Response(JSON.stringify({ ok: true, referenceId: refId }), { status: 200, headers: corsHeaders });
      } catch (err) {
        return new Response(JSON.stringify({ ok: false, error: String(err && err.message || err) }), { status: 500, headers: corsHeaders });
      }
    }

    // ROUTE 1: ORDER PDF RECEIPT (/api/send-receipt)
    try {
      const body = await request.json();
      const toEmail = String(body.email || "").trim();
      const custName = String(body.name || "BharatLens HQ Reader").trim().slice(0, 80);
      const itemTitle = String(body.itemTitle || "BharatLens HQ Report").trim().slice(0, 160);
      const orderId = String(body.orderId || "BLHQ").trim().slice(0, 60);
      const paymentId = String(body.paymentId || "").trim().slice(0, 80);
      const amountInr = Number(body.amountInr || 0);
      const fileUrlRaw = String(body.fileUrl || "").trim();

      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(toEmail)) {
        return new Response(JSON.stringify({ ok: false, error: "Invalid email" }), { status: 400, headers: corsHeaders });
      }
      if (!paymentId || !paymentId.startsWith("pay_")) {
        return new Response(JSON.stringify({ ok: false, error: "Valid Razorpay payment ID required" }), { status: 400, headers: corsHeaders });
      }

      const fullDownloadUrl = fileUrlRaw.startsWith("http")
        ? fileUrlRaw
        : ("https://bharatlenshq.com" + (fileUrlRaw.startsWith("/") ? fileUrlRaw : "/" + fileUrlRaw));

      const subject = `Your BharatLens HQ PDF & Order Receipt (${orderId})`;
      const html = `
        <div style="font-family:Arial,Helvetica,sans-serif;max-width:600px;margin:0 auto;background:#ffffff;border:1px solid #e2e8f0;border-radius:12px;overflow:hidden;">
          <div style="background:#0B2545;color:#ffffff;padding:20px 24px;">
            <div style="font-size:12px;letter-spacing:1.5px;color:#FACC15;font-weight:700;">BHARAT LENS HQ • OFFICIAL DIGITAL DELIVERY</div>
            <h2 style="margin:6px 0 0;font-size:20px;">Thank you for your order, ${custName}!</h2>
          </div>
          <div style="padding:24px;color:#0F172A;line-height:1.6;">
            <p style="margin-top:0;">Your payment has been verified via Razorpay. You can download or view your report anytime using the direct link below:</p>
            <div style="background:#ECFDF5;border:1.5px solid #10B981;border-radius:10px;padding:16px;text-align:center;margin:18px 0;">
              <div style="font-weight:800;color:#065F46;font-size:15px;margin-bottom:10px;">${itemTitle}</div>
              <a href="${fullDownloadUrl}" style="display:inline-block;background:#059669;color:#ffffff;text-decoration:none;font-weight:800;padding:12px 24px;border-radius:8px;font-size:15px;">⬇ Download / View PDF Now</a>
            </div>
            <table style="width:100%;border-collapse:collapse;font-size:13.5px;margin:16px 0;">
              <tr><td style="padding:8px;border-bottom:1px solid #e2e8f0;color:#64748B;">Order ID</td><td style="padding:8px;border-bottom:1px solid #e2e8f0;font-weight:700;">${orderId}</td></tr>
              <tr><td style="padding:8px;border-bottom:1px solid #e2e8f0;color:#64748B;">Razorpay Payment ID</td><td style="padding:8px;border-bottom:1px solid #e2e8f0;font-weight:700;">${paymentId}</td></tr>
              <tr><td style="padding:8px;border-bottom:1px solid #e2e8f0;color:#64748B;">Amount Paid</td><td style="padding:8px;border-bottom:1px solid #e2e8f0;font-weight:700;">₹${amountInr} INR</td></tr>
            </table>
            <p style="font-size:12.5px;color:#475569;">Direct Link: <a href="${fullDownloadUrl}">${fullDownloadUrl}</a></p>
            <p style="font-size:12px;color:#64748B;margin-top:18px;border-top:1px solid #e2e8f0;padding-top:12px;">Need help? Visit <a href="https://bharatlenshq.com/grievance.html">Grievance Portal</a> or write to <a href="mailto:contact@bharatlenshq.com">contact@bharatlenshq.com</a>.<br/>© 2026 BharatLens HQ (https://bharatlenshq.com) — Single-User Non-Resale License.</p>
          </div>
        </div>
      `;
      const text = `Thank you for your BharatLens HQ order, ${custName}!\n\nItem: ${itemTitle}\nOrder ID: ${orderId}\nPayment ID: ${paymentId}\nAmount Paid: Rs. ${amountInr}\n\nDirect PDF Download Link:\n${fullDownloadUrl}\n\nSupport: contact@bharatlenshq.com | https://bharatlenshq.com/grievance.html`;

      const res = await env.EMAIL.send({
        from: { email: "orders@bharatlenshq.com", name: "BharatLens HQ Store" },
        to: toEmail,
        subject,
        html,
        text,
      });

      return new Response(JSON.stringify({ ok: true, result: res }), { status: 200, headers: corsHeaders });
    } catch (err) {
      return new Response(JSON.stringify({ ok: false, error: String(err && err.message || err) }), { status: 500, headers: corsHeaders });
    }
  },
};
