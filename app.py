
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KR Homecare Physiotherapy | Bengaluru</title>
    <style>
        * { box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body {
            margin: 0;
            font-family: Arial, Helvetica, sans-serif;
            color: #183c5a;
            background: #f5f9fc;
            line-height: 1.6;
        }
        a { text-decoration: none; }
        .topbar {
            background: #183c5a;
            color: white;
            text-align: center;
            padding: 9px 16px;
            font-size: 14px;
        }
        header {
            background: white;
            padding: 14px 6%;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 20px;
            box-shadow: 0 2px 12px rgba(24,60,90,.08);
            position: sticky;
            top: 0;
            z-index: 10;
        }
        .brand { display: flex; align-items: center; gap: 12px; }
        .clinic-logo { width: 66px; height: 66px; object-fit: contain; }
        .brand h1 { font-size: 21px; margin: 0; color: #183c5a; line-height: 1.2; }
        .brand span { color: #397fae; font-size: 13px; }
        nav { display: flex; flex-wrap: wrap; gap: 20px; }
        nav a { color: #183c5a; font-weight: 600; font-size: 14px; }
        nav a:hover { color: #397fae; }
        .hero {
            padding: 88px 7%;
            min-height: 440px;
            display: flex;
            align-items: center;
            background: linear-gradient(115deg, #eaf4fb 0%, #f7fbfe 65%, #dcecf7 100%);
        }
        .hero-content { max-width: 720px; }
        .eyebrow { color: #397fae; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; }
        .hero h2 { font-size: clamp(34px, 5vw, 54px); line-height: 1.12; margin: 12px 0; color: #183c5a; }
        .hero p { font-size: 18px; max-width: 620px; color: #49677e; }
        .primary-btn, .secondary-btn {
            display: inline-block;
            padding: 13px 23px;
            border-radius: 7px;
            font-weight: 700;
            margin-top: 15px;
            cursor: pointer;
            border: 0;
            font-size: 15px;
        }
        .primary-btn { background: #397fae; color: white; }
        .primary-btn:hover { background: #28678f; }
        .secondary-btn { background: white; color: #397fae; border: 1px solid #397fae; }
        section.content-section { padding: 65px 7%; }
        .section-heading { text-align: center; margin: 0 auto 35px; max-width: 700px; }
        .section-heading h2 { color: #183c5a; font-size: 32px; margin: 0 0 8px; }
        .section-heading p { color: #60798c; margin: 0; }
        .services-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 18px;
            max-width: 1100px;
            margin: auto;
        }
        .service-card {
            background: white;
            border-radius: 12px;
            padding: 24px;
            box-shadow: 0 5px 20px rgba(24,60,90,.07);
            border: 1px solid #e5eef5;
        }
        .service-card h3 { margin: 0 0 8px; color: #28678f; font-size: 18px; }
        .service-card p { margin: 0; color: #60798c; font-size: 14px; }
        #appointment { background: #eaf4fb; }
        .appointment-wrap {
            max-width: 760px;
            margin: auto;
            background: white;
            padding: 32px;
            border-radius: 14px;
            box-shadow: 0 8px 28px rgba(24,60,90,.09);
        }
        .form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 17px; }
        .field { display: flex; flex-direction: column; gap: 6px; }
        .field.full { grid-column: 1 / -1; }
        label { font-weight: 700; font-size: 14px; }
        input, select, textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid #cbdbe7;
            border-radius: 7px;
            font: inherit;
            color: #183c5a;
            background: white;
        }
        input:focus, select:focus, textarea:focus {
            outline: 2px solid #9bc7e3;
            border-color: #397fae;
        }
        textarea { min-height: 90px; resize: vertical; }
        .form-note { font-size: 13px; color: #6b8293; margin: 12px 0 0; }
        .contact-box {
            max-width: 900px;
            margin: auto;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 20px;
        }
        .contact-item {
            background: white;
            padding: 22px;
            border-radius: 10px;
            box-shadow: 0 4px 16px rgba(24,60,90,.06);
        }
        .contact-item h3 { margin: 0 0 6px; color: #397fae; }
        .contact-item p { margin: 0; color: #536f83; }
        footer {
            text-align: center;
            background: #183c5a;
            color: white;
            padding: 20px;
            font-size: 14px;
        }
        .whatsapp-float {
            position: fixed;
            bottom: 25px;
            right: 25px;
            width: 65px;
            height: 65px;
            background: #25D366;
            color: white;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            text-decoration: none;
            font-size: 32px;
            z-index: 999999;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        }
        @media (max-width: 700px) {
            header { flex-direction: column; align-items: flex-start; }
            nav { gap: 12px; }
            .hero { padding: 65px 7%; }
            .form-grid { grid-template-columns: 1fr; }
            .field.full { grid-column: auto; }
            .appointment-wrap { padding: 22px; }
        }
    </style>
</head>
<body>
    <div class="topbar">Home Physiotherapy Services in Bengaluru | Call: 9398446983</div>
    <header>
        <div class="brand">
            <img src="/static/logo.png" class="clinic-logo" alt="KR Homecare Physiotherapy logo"
                 onerror="this.style.display='none'">
            <div>
                <h1>KR Homecare Physiotherapy</h1>
                <span>Your Health, Our Priority</span>
            </div>
        </div>
        <nav>
            <a href="#home">Home</a>
            <a href="#services">Services</a>
            <a href="#appointment">Appointment</a>
            <a href="#contact">Contact</a>
        </nav>
    </header>

    <main>
        <section class="hero" id="home">
            <div class="hero-content">
                <div class="eyebrow">Professional homecare physiotherapy</div>
                <h2>Move Better. Feel Better. Live Better.</h2>
                <p>Personalised physiotherapy care to help you recover, regain mobility and live a healthier life — in the comfort of your home.</p>
                <a class="primary-btn" href="#appointment">Book an Appointment</a>
                <a class="secondary-btn" href="#services">Explore Services</a>
            </div>
        </section>

        <section class="content-section" id="services">
            <div class="section-heading">
                <h2>Our Physiotherapy Services</h2>
                <p>Care and rehabilitation tailored to your needs.</p>
            </div>
            <div class="services-grid">
                <article class="service-card"><h3>Back Pain Treatment</h3><p>Support to reduce back discomfort and improve movement.</p></article>
                <article class="service-card"><h3>Neck Pain Treatment</h3><p>Care focused on neck mobility, posture and pain management.</p></article>
                <article class="service-card"><h3>Sports Injury Rehabilitation</h3><p>Guided rehabilitation to help you return to activity safely.</p></article>
                <article class="service-card"><h3>Joint Pain Treatment</h3><p>Physiotherapy support for joint movement and function.</p></article>
                <article class="service-card"><h3>Post-Surgery Rehabilitation</h3><p>Recovery support following surgery, based on your needs.</p></article>
                <article class="service-card"><h3>Exercise Therapy</h3><p>Individualised exercises to build strength and flexibility.</p></article>
                <article class="service-card"><h3>Robotic Spine Mobilisation</h3><p>Specialised spine mobilisation service. Assessment is required.</p></article>
            </div>
        </section>

        <section class="content-section" id="appointment">
            <div class="section-heading">
                <h2>Book an Appointment</h2>
                <p>Fill in your details. Your appointment request will be prepared in WhatsApp for you to send.</p>
            </div>
            <div class="appointment-wrap">
                <form id="appointmentForm">
                    <div class="form-grid">
                        <div class="field">
                            <label for="patientName">Patient name *</label>
                            <input id="patientName" name="patientName" required>
                        </div>
                        <div class="field">
                            <label for="patientPhone">Phone number *</label>
                            <input id="patientPhone" name="patientPhone" type="tel" required>
                        </div>
                        <div class="field">
                            <label for="appointmentDate">Preferred date *</label>
                            <input id="appointmentDate" name="appointmentDate" type="date" required>
                        </div>
                        <div class="field">
                            <label for="treatment">Treatment required *</label>
                            <select id="treatment" name="treatment" required>
                                <option value="">Select a service</option>
                                <option>Back Pain Treatment</option>
                                <option>Neck Pain Treatment</option>
                                <option>Sports Injury Rehabilitation</option>
                                <option>Joint Pain Treatment</option>
                                <option>Post-Surgery Rehabilitation</option>
                                <option>Exercise Therapy</option>
                                <option>Robotic Spine Mobilisation</option>
                                <option>Other / Not sure</option>
                            </select>
                        </div>
                        <div class="field full">
                            <label for="visitAddress">Home visit address *</label>
                            <textarea id="visitAddress" name="visitAddress" required></textarea>
                        </div>
                        <div class="field full">
                            <label for="message">Additional message (optional)</label>
                            <textarea id="message" name="message"></textarea>
                        </div>
                    </div>
                    <button class="primary-btn" type="submit">Send Appointment Request on WhatsApp</button>
                    <p class="form-note">WhatsApp will open with your details. Please press Send in WhatsApp to submit your request.</p>
                </form>
            </div>
        </section>

        <section class="content-section" id="contact">
            <div class="section-heading">
                <h2>Contact Us</h2>
                <p>We are here to help you take the next step towards better movement.</p>
            </div>
            <div class="contact-box">
                <div class="contact-item"><h3>Phone</h3><p>9398446983</p></div>
                <div class="contact-item"><h3>Location</h3><p>Jakkur, Bengaluru, Karnataka 560064</p></div>
                <div class="contact-item"><h3>Working Hours</h3><p>Every day, 9:00 AM – 8:00 PM</p></div>
            </div>
            <div style="text-align:center; margin-top:25px;">
                <a class="primary-btn" href="#appointment">Book an Appointment</a>
            </div>
        </section>
    </main>
    <footer>© 2026 KR Homecare Physiotherapy. Your Health, Our Priority.</footer>

    <script>
        const appointmentForm = document.getElementById("appointmentForm");
        appointmentForm.addEventListener("submit", function(event) {
            event.preventDefault();
            if (!appointmentForm.reportValidity()) return;

            const name = document.getElementById("patientName").value.trim();
            const phone = document.getElementById("patientPhone").value.trim();
            const date = document.getElementById("appointmentDate").value;
            const treatment = document.getElementById("treatment").value;
            const address = document.getElementById("visitAddress").value.trim();
            const message = document.getElementById("message").value.trim();

            const text = [
                "Hello KR Homecare Physiotherapy, I would like to book an appointment.",
                "",
                "Patient name: " + name,
                "Phone number: " + phone,
                "Preferred date: " + date,
                "Treatment: " + treatment,
                "Home visit address: " + address,
                "Additional message: " + (message || "None")
            ].join(String.fromCharCode(10));

            const whatsappUrl = "https://wa.me/919398446983?text=" + encodeURIComponent(text);
            window.open(whatsappUrl, "_blank");
        });
    </script>

    <a class="whatsapp-float"
       href="https://wa.me/919398446983"
       target="_blank"
       rel="noopener noreferrer"
       aria-label="Chat on WhatsApp">✆</a>
</body>
</html>
"""


@app.route("/robots.txt")
def robots():
    return """User-agent: *
Allow: /

Sitemap: https://kr-homecare-physiotherapy.onrender.com/sitemap.xml
""", 200, {"Content-Type": "text/plain"}


@app.route("/sitemap.xml")
def sitemap():
    return """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url>
        <loc>https://kr-homecare-physiotherapy.onrender.com/</loc>
        <changefreq>weekly</changefreq>
        <priority>1.0</priority>
    </url>
</urlset>
""", 200, {"Content-Type": "application/xml"}


@app.route("/")
def home():
    return render_template_string(PAGE)


@app.route("/googlebf0c340fbba23087.html")
def google_verification():
    return app.send_static_file("googlebf0c340fbba23087.html")


@app.route("/BingSiteAuth.xml")
def bing_verification():
    return app.send_static_file("BingSiteAuth.xml")


if __name__ == "__main__":
    app.run(debug=True)
