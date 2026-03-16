from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>TechCadd Cloud Training</title>
  <link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700;800&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet"/>
  <style>
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    :root {
      --navy:     #0B1F3A;
      --blue:     #1A56DB;
      --sky:      #3B82F6;
      --accent:   #F59E0B;
      --light:    #EFF6FF;
      --white:    #FFFFFF;
      --muted:    #64748B;
      --border:   #DBEAFE;
      --card-bg:  #FFFFFF;
      --text:     #1E293B;
      --radius:   14px;
      --shadow:   0 4px 24px rgba(11,31,58,0.08);
      --shadow-lg:0 8px 40px rgba(11,31,58,0.13);
    }

    html { scroll-behavior: smooth; }

    body {
      font-family: 'DM Sans', sans-serif;
      background: var(--light);
      color: var(--text);
      line-height: 1.6;
    }

    /* ── HEADER ─────────────────────────────────── */
    header {
      background: linear-gradient(135deg, var(--navy) 0%, #173A6B 60%, #1A56DB 100%);
      position: sticky; top: 0; z-index: 100;
      padding: 0 2rem;
      display: flex; align-items: center; justify-content: space-between;
      height: 72px;
      box-shadow: 0 2px 20px rgba(0,0,0,0.25);
    }

    .logo-wrap { display: flex; align-items: center; gap: 14px; }

    .logo-icon {
      width: 44px; height: 44px;
      background: linear-gradient(135deg, var(--accent), #FBBF24);
      border-radius: 10px;
      display: grid; place-items: center;
      font-family: 'Sora', sans-serif;
      font-weight: 800; font-size: 1.1rem; color: var(--navy);
      flex-shrink: 0;
      box-shadow: 0 2px 12px rgba(245,158,11,0.4);
    }

    .logo-text h1 {
      font-family: 'Sora', sans-serif;
      font-size: 1.15rem; font-weight: 700;
      color: var(--white); letter-spacing: -0.3px;
    }
    .logo-text p {
      font-size: 0.72rem; color: #93C5FD;
      letter-spacing: 0.5px; text-transform: uppercase;
    }

    nav a {
      color: #BFDBFE; text-decoration: none;
      font-size: 0.85rem; font-weight: 500;
      margin-left: 1.6rem;
      transition: color 0.2s;
    }
    nav a:hover { color: var(--white); }

    /* ── HERO ─────────────────────────────────────── */
    .hero {
      background: linear-gradient(135deg, var(--navy) 0%, #1A3A6B 100%);
      padding: 72px 2rem 80px;
      text-align: center;
      position: relative; overflow: hidden;
    }
    .hero::before {
      content: '';
      position: absolute; inset: 0;
      background: radial-gradient(ellipse 80% 60% at 50% 0%, rgba(59,130,246,0.18) 0%, transparent 70%);
      pointer-events: none;
    }
    .hero-badge {
      display: inline-block;
      background: rgba(245,158,11,0.15);
      border: 1px solid rgba(245,158,11,0.4);
      color: var(--accent);
      font-size: 0.78rem; font-weight: 600;
      padding: 5px 16px; border-radius: 50px;
      letter-spacing: 1px; text-transform: uppercase;
      margin-bottom: 20px;
      animation: fadeDown 0.6s ease both;
    }
    .hero h2 {
      font-family: 'Sora', sans-serif;
      font-size: clamp(2rem, 5vw, 3.2rem);
      font-weight: 800; color: var(--white);
      line-height: 1.15; letter-spacing: -1px;
      margin-bottom: 16px;
      animation: fadeDown 0.7s ease 0.1s both;
    }
    .hero h2 span { color: #60A5FA; }
    .hero p {
      color: #93C5FD; font-size: 1.05rem;
      max-width: 520px; margin: 0 auto 32px;
      animation: fadeDown 0.7s ease 0.2s both;
    }
    .hero-btns { display: flex; gap: 12px; justify-content: center; flex-wrap: wrap;
      animation: fadeDown 0.7s ease 0.3s both; }
    .btn {
      padding: 12px 28px; border-radius: 8px;
      font-weight: 600; font-size: 0.9rem;
      cursor: pointer; border: none; text-decoration: none;
      transition: transform 0.15s, box-shadow 0.15s;
      display: inline-block;
    }
    .btn:hover { transform: translateY(-2px); box-shadow: var(--shadow-lg); }
    .btn-primary { background: var(--accent); color: var(--navy); }
    .btn-outline {
      background: transparent;
      border: 1.5px solid rgba(255,255,255,0.35);
      color: var(--white);
    }
    .btn-outline:hover { background: rgba(255,255,255,0.08); }

    /* ── STATS BAR ────────────────────────────────── */
    .stats-bar {
      background: var(--white);
      display: flex; flex-wrap: wrap;
      justify-content: center; gap: 0;
      box-shadow: var(--shadow);
    }
    .stat-item {
      flex: 1; min-width: 160px;
      padding: 20px 24px; text-align: center;
      border-right: 1px solid var(--border);
    }
    .stat-item:last-child { border-right: none; }
    .stat-num {
      font-family: 'Sora', sans-serif;
      font-size: 1.7rem; font-weight: 800;
      color: var(--blue);
    }
    .stat-label { font-size: 0.8rem; color: var(--muted); margin-top: 2px; }

    /* ── MAIN GRID ────────────────────────────────── */
    main {
      max-width: 1200px; margin: 0 auto;
      padding: 52px 1.5rem 64px;
    }

    .section-title {
      font-family: 'Sora', sans-serif;
      font-size: 1.5rem; font-weight: 700;
      color: var(--navy); margin-bottom: 24px;
      display: flex; align-items: center; gap: 10px;
    }
    .section-title .icon {
      width: 34px; height: 34px;
      background: var(--blue);
      border-radius: 8px;
      display: grid; place-items: center;
      font-size: 1rem; flex-shrink: 0;
    }

    /* ── COURSE DETAILS ───────────────────────────── */
    .course-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 20px; margin-bottom: 52px;
    }
    .course-card {
      background: var(--card-bg);
      border-radius: var(--radius);
      padding: 28px 24px;
      box-shadow: var(--shadow);
      border: 1px solid var(--border);
      position: relative; overflow: hidden;
      transition: transform 0.2s, box-shadow 0.2s;
    }
    .course-card:hover { transform: translateY(-4px); box-shadow: var(--shadow-lg); }
    .course-card::before {
      content: '';
      position: absolute; top: 0; left: 0; right: 0;
      height: 4px;
      background: linear-gradient(90deg, var(--blue), var(--sky));
    }
    .course-card.accent::before { background: linear-gradient(90deg, var(--accent), #FBBF24); }
    .course-card.green::before  { background: linear-gradient(90deg, #10B981, #34D399); }
    .card-icon { font-size: 2rem; margin-bottom: 12px; }
    .card-label { font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px;
      color: var(--muted); margin-bottom: 6px; }
    .card-value {
      font-family: 'Sora', sans-serif;
      font-size: 1.25rem; font-weight: 700; color: var(--navy);
    }
    .card-sub { font-size: 0.82rem; color: var(--muted); margin-top: 4px; }

    /* ── ADMISSION BANNER ─────────────────────────── */
    .admission-banner {
      background: linear-gradient(135deg, #10B981 0%, #059669 100%);
      border-radius: var(--radius);
      padding: 28px 32px;
      display: flex; align-items: center; justify-content: space-between;
      flex-wrap: wrap; gap: 16px;
      margin-bottom: 52px;
      box-shadow: 0 4px 20px rgba(16,185,129,0.25);
    }
    .admission-banner .text h3 {
      font-family: 'Sora', sans-serif;
      font-size: 1.3rem; font-weight: 700; color: white;
    }
    .admission-banner .text p { color: #A7F3D0; font-size: 0.88rem; margin-top: 4px; }
    .btn-white {
      background: white; color: #059669;
      font-weight: 700; padding: 11px 24px;
      border-radius: 8px; border: none;
      cursor: pointer; font-size: 0.88rem;
      transition: transform 0.15s, box-shadow 0.15s;
      white-space: nowrap;
    }
    .btn-white:hover { transform: translateY(-2px); box-shadow: 0 4px 16px rgba(0,0,0,0.15); }

    /* ── TWO-COL LAYOUT ───────────────────────────── */
    .two-col {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 28px; margin-bottom: 52px;
    }
    @media(max-width:768px) { .two-col { grid-template-columns: 1fr; } }

    /* ── LIBRARY ──────────────────────────────────── */
    .library-card {
      background: var(--card-bg);
      border-radius: var(--radius);
      padding: 28px 24px;
      box-shadow: var(--shadow);
      border: 1px solid var(--border);
      height: fit-content;
    }
    .book-item {
      display: flex; align-items: center; gap: 14px;
      padding: 13px 0;
      border-bottom: 1px solid var(--border);
      transition: background 0.15s;
    }
    .book-item:last-child { border-bottom: none; padding-bottom: 0; }
    .book-item:first-child { padding-top: 0; }
    .book-num {
      width: 30px; height: 30px;
      background: var(--light);
      border: 1px solid var(--border);
      border-radius: 7px;
      display: grid; place-items: center;
      font-size: 0.75rem; font-weight: 700;
      color: var(--blue); flex-shrink: 0;
    }
    .book-info strong { display: block; font-size: 0.9rem; color: var(--navy); font-weight: 600; }
    .book-info span { font-size: 0.77rem; color: var(--muted); }
    .book-badge {
      margin-left: auto; flex-shrink: 0;
      background: #EFF6FF; color: var(--blue);
      font-size: 0.7rem; font-weight: 600;
      padding: 3px 10px; border-radius: 50px;
      border: 1px solid var(--border);
    }

    /* ── NOTICES ──────────────────────────────────── */
    .notice-list { display: flex; flex-direction: column; gap: 12px; }
    .notice-item {
      background: var(--card-bg);
      border-radius: 10px;
      padding: 16px 18px;
      box-shadow: var(--shadow);
      border: 1px solid var(--border);
      display: flex; align-items: flex-start; gap: 14px;
      transition: transform 0.15s;
    }
    .notice-item:hover { transform: translateX(4px); }
    .notice-dot {
      width: 10px; height: 10px; border-radius: 50%;
      flex-shrink: 0; margin-top: 5px;
    }
    .dot-red    { background: #EF4444; box-shadow: 0 0 6px rgba(239,68,68,0.4); }
    .dot-blue   { background: var(--blue); box-shadow: 0 0 6px rgba(26,86,219,0.4); }
    .dot-green  { background: #10B981; box-shadow: 0 0 6px rgba(16,185,129,0.4); }
    .dot-amber  { background: var(--accent); box-shadow: 0 0 6px rgba(245,158,11,0.4); }
    .notice-body strong { font-size: 0.9rem; color: var(--navy); font-weight: 600; display: block; }
    .notice-body p { font-size: 0.79rem; color: var(--muted); margin-top: 2px; }
    .notice-tag {
      margin-left: auto; flex-shrink: 0;
      font-size: 0.7rem; font-weight: 600;
      padding: 3px 10px; border-radius: 50px;
    }
    .tag-urgent { background: #FEF2F2; color: #EF4444; }
    .tag-info   { background: #EFF6FF; color: var(--blue); }
    .tag-event  { background: #F0FDF4; color: #10B981; }

    /* ── SCHEDULE ─────────────────────────────────── */
    .schedule-wrap { margin-bottom: 52px; }
    .schedule-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 16px;
    }
    .schedule-card {
      background: var(--card-bg);
      border-radius: var(--radius);
      padding: 22px 18px;
      box-shadow: var(--shadow);
      border: 1px solid var(--border);
      text-align: center;
      transition: transform 0.2s, box-shadow 0.2s;
      cursor: default;
    }
    .schedule-card:hover { transform: translateY(-4px); box-shadow: var(--shadow-lg); }
    .schedule-card.active { background: var(--blue); border-color: var(--blue); }
    .schedule-card.active .day-name, .schedule-card.active .subject { color: white; }
    .schedule-card.active .time-tag { background: rgba(255,255,255,0.2); color: white; }
    .day-name {
      font-family: 'Sora', sans-serif;
      font-size: 0.72rem; font-weight: 700;
      letter-spacing: 1.5px; text-transform: uppercase;
      color: var(--muted); margin-bottom: 10px;
    }
    .subject-icon { font-size: 1.8rem; margin-bottom: 10px; }
    .subject {
      font-family: 'Sora', sans-serif;
      font-size: 0.95rem; font-weight: 700; color: var(--navy);
      margin-bottom: 8px;
    }
    .time-tag {
      display: inline-block;
      background: var(--light); color: var(--blue);
      font-size: 0.72rem; font-weight: 600;
      padding: 4px 10px; border-radius: 50px;
    }

    /* ── FOOTER ───────────────────────────────────── */
    footer {
      background: var(--navy);
      color: #93C5FD;
      padding: 52px 2rem 0;
    }
    .footer-inner {
      max-width: 1200px; margin: 0 auto;
      display: grid;
      grid-template-columns: 2fr 1fr 1fr;
      gap: 40px;
    }
    @media(max-width:768px) { .footer-inner { grid-template-columns: 1fr; } }
    .footer-brand h3 {
      font-family: 'Sora', sans-serif;
      font-size: 1.2rem; font-weight: 700;
      color: white; margin-bottom: 10px;
    }
    .footer-brand p { font-size: 0.85rem; line-height: 1.7; }
    .footer-col h4 {
      font-family: 'Sora', sans-serif;
      font-size: 0.8rem; font-weight: 700;
      color: white; letter-spacing: 1px;
      text-transform: uppercase; margin-bottom: 14px;
    }
    .footer-col a, .footer-col p {
      display: block; font-size: 0.85rem;
      color: #93C5FD; text-decoration: none;
      margin-bottom: 8px; line-height: 1.5;
    }
    .footer-col a:hover { color: white; }
    .footer-bottom {
      max-width: 1200px; margin: 36px auto 0;
      border-top: 1px solid rgba(255,255,255,0.08);
      padding: 20px 0;
      display: flex; justify-content: space-between;
      flex-wrap: wrap; gap: 8px;
      font-size: 0.8rem; color: #64748B;
    }

    /* ── ANIMATIONS ───────────────────────────────── */
    @keyframes fadeDown {
      from { opacity: 0; transform: translateY(-16px); }
      to   { opacity: 1; transform: translateY(0); }
    }
    .reveal {
      opacity: 0; transform: translateY(20px);
      transition: opacity 0.5s ease, transform 0.5s ease;
    }
    .reveal.visible { opacity: 1; transform: translateY(0); }

    /* ── RESPONSIVE NAV ───────────────────────────── */
    @media(max-width:640px) { nav { display: none; } }
  </style>
</head>
<body>

<!-- ─────────────── HEADER ─────────────── -->
<header>
  <div class="logo-wrap">
    <div class="logo-icon">TC</div>
    <div class="logo-text">
      <h1>TechCadd Cloud Training</h1>
      <p>Job Oriented Cloud Computing Training</p>
    </div>
  </div>
  <nav>
    <a href="#courses">Courses</a>
    <a href="#library">Library</a>
    <a href="#notices">Notices</a>
    <a href="#schedule">Schedule</a>
    <a href="#contact">Contact</a>
  </nav>
</header>

<!-- ─────────────── HERO ─────────────── -->
<section class="hero">
  <div class="hero-badge">🎓 New Batch Starting Soon</div>
  <h2>Master the <span>Cloud</span> &amp;<br/>Land Your Dream Job</h2>
  <p>Industry-aligned curriculum, hands-on labs, and expert mentors to get you cloud-certified and job-ready.</p>
  <div class="hero-btns">
    <a href="#courses" class="btn btn-primary">Explore Courses</a>
    <a href="#contact" class="btn btn-outline">Contact Us</a>
  </div>
</section>

<!-- ─────────────── STATS BAR ─────────────── -->
<div class="stats-bar">
  <div class="stat-item"><div class="stat-num">500+</div><div class="stat-label">Students Trained</div></div>
  <div class="stat-item"><div class="stat-num">95%</div><div class="stat-label">Placement Rate</div></div>
  <div class="stat-item"><div class="stat-num">6</div><div class="stat-label">Months Duration</div></div>
  <div class="stat-item"><div class="stat-num">12+</div><div class="stat-label">Industry Certifications</div></div>
  <div class="stat-item"><div class="stat-num">20+</div><div class="stat-label">Expert Mentors</div></div>
</div>

<!-- ─────────────── MAIN ─────────────── -->
<main>

  <!-- COURSE DETAILS -->
  <section id="courses">
    <div class="section-title reveal"><span class="icon">📚</span> Course Details</div>
    <div class="course-grid reveal">
      <div class="course-card">
        <div class="card-icon">☁️</div>
        <div class="card-label">Course Name</div>
        <div class="card-value">Cloud Computing</div>
        <div class="card-sub">AWS · Azure · GCP Fundamentals</div>
      </div>
      <div class="course-card accent">
        <div class="card-icon">⏱️</div>
        <div class="card-label">Duration</div>
        <div class="card-value">6 Months</div>
        <div class="card-sub">Monday – Saturday · 2 hrs/day</div>
      </div>
      <div class="course-card">
        <div class="card-icon">💳</div>
        <div class="card-label">Course Fees</div>
        <div class="card-value">₹35,000</div>
        <div class="card-sub">EMI available · No hidden charges</div>
      </div>
      <div class="course-card green">
        <div class="card-icon">🏆</div>
        <div class="card-label">Certification</div>
        <div class="card-value">AWS + DevOps</div>
        <div class="card-sub">Industry-recognised certificates</div>
      </div>
    </div>

    <!-- ADMISSION BANNER -->
    <div class="admission-banner reveal">
      <div class="text">
        <h3>🎉 Admissions are Now Open!</h3>
        <p>Limited seats available — New batch starts 1st of next month. Enroll today!</p>
      </div>
      <button class="btn-white" onclick="alert('Thank you for your interest! Please call us at +91 98765 43210 to enroll.')">Apply Now →</button>
    </div>
  </section>

  <!-- LIBRARY + NOTICES (two-col) -->
  <div class="two-col">

    <!-- LIBRARY -->
    <section id="library">
      <div class="section-title reveal"><span class="icon">📖</span> Library</div>
      <div class="library-card reveal">
        <div class="book-item">
          <div class="book-num">01</div>
          <div class="book-info">
            <strong>AWS Basics</strong>
            <span>Amazon Web Services – Beginner Guide</span>
          </div>
          <span class="book-badge">Available</span>
        </div>
        <div class="book-item">
          <div class="book-num">02</div>
          <div class="book-info">
            <strong>Python for Cloud</strong>
            <span>Automating Cloud with Python</span>
          </div>
          <span class="book-badge">Available</span>
        </div>
        <div class="book-item">
          <div class="book-num">03</div>
          <div class="book-info">
            <strong>Linux Fundamentals</strong>
            <span>Command Line &amp; Shell Scripting</span>
          </div>
          <span class="book-badge">Available</span>
        </div>
        <div class="book-item">
          <div class="book-num">04</div>
          <div class="book-info">
            <strong>DevOps Handbook</strong>
            <span>CI/CD, Docker &amp; Kubernetes</span>
          </div>
          <span class="book-badge">Available</span>
        </div>
        <div class="book-item">
          <div class="book-num">05</div>
          <div class="book-info">
            <strong>Terraform in Action</strong>
            <span>Infrastructure as Code Guide</span>
          </div>
          <span class="book-badge">Available</span>
        </div>
      </div>
    </section>

    <!-- NOTICES -->
    <section id="notices">
      <div class="section-title reveal"><span class="icon">📢</span> Daily Notices</div>
      <div class="notice-list reveal">
        <div class="notice-item">
          <div class="notice-dot dot-red"></div>
          <div class="notice-body">
            <strong>AWS EC2 Practical Session Tomorrow</strong>
            <p>Lab 3 — Launching &amp; managing EC2 instances. Bring your AWS credentials.</p>
          </div>
          <span class="notice-tag tag-urgent">Urgent</span>
        </div>
        <div class="notice-item">
          <div class="notice-dot dot-amber"></div>
          <div class="notice-body">
            <strong>Assignment Submission Deadline</strong>
            <p>Module 2 assignments due by Friday 5:00 PM. Late submissions not accepted.</p>
          </div>
          <span class="notice-tag tag-urgent">Deadline</span>
        </div>
        <div class="notice-item">
          <div class="notice-dot dot-green"></div>
          <div class="notice-body">
            <strong>Guest Lecture on DevOps</strong>
            <p>Sr. DevOps Engineer from TCS will conduct a live session on Saturday at 10 AM.</p>
          </div>
          <span class="notice-tag tag-event">Event</span>
        </div>
        <div class="notice-item">
          <div class="notice-dot dot-blue"></div>
          <div class="notice-body">
            <strong>Mock Interview Drive</strong>
            <p>Cloud &amp; DevOps mock interviews scheduled next week. Register with coordinator.</p>
          </div>
          <span class="notice-tag tag-info">Info</span>
        </div>
      </div>
    </section>

  </div>

  <!-- SCHEDULE -->
  <section id="schedule" class="schedule-wrap">
    <div class="section-title reveal"><span class="icon">🗓️</span> Weekly Lecture Schedule</div>
    <div class="schedule-grid reveal">
      <div class="schedule-card">
        <div class="day-name">Monday</div>
        <div class="subject-icon">🖥️</div>
        <div class="subject">AWS EC2</div>
        <span class="time-tag">10:00 – 12:00</span>
      </div>
      <div class="schedule-card active">
        <div class="day-name">Tuesday</div>
        <div class="subject-icon">🐧</div>
        <div class="subject">Linux</div>
        <span class="time-tag">10:00 – 12:00</span>
      </div>
      <div class="schedule-card">
        <div class="day-name">Wednesday</div>
        <div class="subject-icon">🐍</div>
        <div class="subject">Python</div>
        <span class="time-tag">10:00 – 12:00</span>
      </div>
      <div class="schedule-card">
        <div class="day-name">Thursday</div>
        <div class="subject-icon">🪣</div>
        <div class="subject">AWS S3</div>
        <span class="time-tag">10:00 – 12:00</span>
      </div>
      <div class="schedule-card">
        <div class="day-name">Friday</div>
        <div class="subject-icon">⚙️</div>
        <div class="subject">DevOps Basics</div>
        <span class="time-tag">10:00 – 12:00</span>
      </div>
    </div>
  </section>

</main>

<!-- ─────────────── FOOTER ─────────────── -->
<footer id="contact">
  <div class="footer-inner">
    <div class="footer-brand">
      <h3>TechCadd Cloud Training</h3>
      <p>Empowering the next generation of cloud professionals with hands-on, industry-relevant training. Our mission is to make cloud education accessible and career-focused.</p>
    </div>
    <div class="footer-col">
      <h4>Quick Links</h4>
      <a href="#courses">Courses</a>
      <a href="#library">Library</a>
      <a href="#notices">Notices</a>
      <a href="#schedule">Schedule</a>
    </div>
    <div class="footer-col">
      <h4>Contact Us</h4>
      <p>📍 123, Tech Park, Sector 18<br/>Gurugram, Haryana 122015</p>
      <p>📞 +91 98765 43210</p>
      <p>✉️ info@techcadd.in</p>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© 2025 TechCadd Cloud Training. All rights reserved.</span>
    <span>Designed with ❤️ for aspiring cloud engineers</span>
  </div>
</footer>

<script>
  // Scroll reveal
  const revealEls = document.querySelectorAll('.reveal');
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((e, i) => {
      if (e.isIntersecting) {
        setTimeout(() => e.target.classList.add('visible'), i * 80);
        observer.unobserve(e.target);
      }
    });
  }, { threshold: 0.12 });
  revealEls.forEach(el => observer.observe(el));

  // Highlight today's schedule card
  const days = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
  const today = days[new Date().getDay()];
  document.querySelectorAll('.schedule-card').forEach(card => {
    if (card.querySelector('.day-name').textContent.trim() === today) {
      card.classList.add('active');
    } else {
      card.classList.remove('active');
    }
  });
</script>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True)
