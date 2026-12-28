<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{{TITLE}}</title>
  <style>
    :root {
      --bg: #f6f8fb;
      --card: #ffffff;
      --text: #0f172a;
      --muted: #475569;
      --border: #e2e8f0;
      --accent: #1d4ed8;
      --accent-soft: #eff6ff;
      --badge-bg: #ecfdf5;
      --badge-text: #047857;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }
    .container {
      max-width: 1040px;
      margin: 0 auto;
      padding: 2rem 1.25rem 4rem;
    }
    .hero {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 2rem;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 1.5rem;
      margin-bottom: 1.5rem;
    }
    .pill {
      display: inline-block;
      background: var(--badge-bg);
      color: var(--badge-text);
      font-weight: 600;
      font-size: 0.85rem;
      padding: 0.3rem 0.75rem;
      border-radius: 999px;
      margin-bottom: 0.75rem;
    }
    h1 { margin: 0 0 0.5rem; font-size: 1.9rem; line-height: 1.2; }
    .lead { margin: 0; color: var(--muted); max-width: 62ch; }
    .btn {
      display: inline-block;
      background: var(--accent);
      color: #ffffff;
      text-decoration: none;
      font-weight: 600;
      padding: 0.85rem 1.4rem;
      border-radius: 10px;
      white-space: nowrap;
    }
    .meta-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 1rem;
      margin-bottom: 1.5rem;
    }
    .stat-card, .panel {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 1.4rem;
    }
    .stat-label {
      font-size: 0.8rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--muted);
      margin-bottom: 0.35rem;
    }
    .stat-value { font-size: 1.1rem; font-weight: 700; }
    .two-col {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 1.5rem;
      margin-bottom: 1.5rem;
    }
    h2 { margin: 0 0 0.9rem; font-size: 1.2rem; }
    h3 { margin: 1rem 0 0.5rem; font-size: 0.95rem; color: var(--accent); }
    ul { margin: 0; padding-left: 1.2rem; }
    li { margin-bottom: 0.45rem; }
    .timeline-row {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 1rem;
      padding: 0.7rem 0;
      border-bottom: 1px solid var(--border);
    }
    .timeline-row:last-child { border-bottom: none; }
    .stage-title { font-weight: 600; }
    .stage-meta { color: var(--muted); font-size: 0.92rem; }
    .cta-banner {
      background: var(--accent-soft);
      border: 1px solid #bfdbfe;
      border-radius: 14px;
      padding: 1.5rem 2rem;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 1rem;
    }
  </style>
</head>
<body>
  <main class="container">
    <section class="hero">
      <div>
        <span class="pill">{{COHORT_SIZE}}</span>
        <h1>{{TITLE}}</h1>
        <p class="lead">{{SUMMARY}}</p>
      </div>
      <a class="btn" href="{{APPLY_URL}}" target="_blank" rel="noopener noreferrer">
        Apply for Internship
      </a>
    </section>

    <section class="meta-grid">
      <div class="stat-card">
        <div class="stat-label">Cohort Size</div>
        <div class="stat-value">{{COHORT_SIZE}}</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Term</div>
        <div class="stat-value">{{TERM}}</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Location</div>
        <div class="stat-value">{{LOCATION}}</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Target Start</div>
        <div class="stat-value">June 2027</div>
      </div>
    </section>

    <section class="two-col">
      <div class="panel">
        <h2>Qualifications</h2>
        <h3>Required</h3>
        <ul>{{REQUIRED_QUALIFICATIONS_HTML}}</ul>
        <h3>Nice to Have</h3>
        <ul>{{PREFERRED_QUALIFICATIONS_HTML}}</ul>
      </div>

      <div class="panel">
        <h2>Role Overview &amp; Perks</h2>
        <h3>What You Will Do</h3>
        <ul>{{RESPONSIBILITIES_HTML}}</ul>
        <h3>Perks &amp; Mentorship</h3>
        <ul>{{PERKS_HTML}}</ul>
      </div>
    </section>

    <section class="panel" style="margin-bottom: 1.5rem;">
      <h2>Application Dates &amp; Hiring Timeline</h2>
      {{TIMELINE_HTML}}
    </section>

    <section class="cta-banner">
      <div>
        <h2 style="margin-bottom: 0.25rem;">Ready to build with a small engineering team?</h2>
        <p class="lead">Review the qualifications above and submit your application before the deadline.</p>
      </div>
      <a class="btn" href="{{APPLY_URL}}" target="_blank" rel="noopener noreferrer">
        Submit Application
      </a>
    </section>
  </main>
</body>
</html>
