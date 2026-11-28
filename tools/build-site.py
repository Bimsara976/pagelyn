#!/usr/bin/env python3
"""
Builds the Pagelyn website into docs/ (served by GitHub Pages).

    python3 tools/build-site.py   (set PAGELYN_CONTACT_EMAIL to use a different contact address)

Edit the page text in this file, not in docs/*.html, then run it again: the header and
footer are shared by every page. Stylesheet and settings live in docs/assets/.
"""
import os
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs"
EMAIL = os.environ.get("PAGELYN_CONTACT_EMAIL", "support@kileai.com")
COPYRIGHT = "© 2026 Bimsara Kumarasinghe under ASSIGNMENT AMIGO LTD &amp; Kile AI"
PUBLISHER = "Kile AI"
COMPANY = "ASSIGNMENT AMIGO LTD"
COMPANY_NO = "15817096"
ADDRESS = ["C/O 15817096 - Companies House Default Address", "PO Box 4385", "Cardiff", "CF14 8LH", "United Kingdom"]
WEBSITE = "https://kileai.com/"
ENTITY = f"{PUBLISHER} ({COMPANY}, company number {COMPANY_NO}, registered in the United Kingdom)"
ADDRESS_HTML = "<br>".join(ADDRESS)
UPDATED = "28 November 2026"
PLAY = "https://play.google.com/store/apps/details?id=app.pagelyn"

PAGES = [  # file, nav label, title
    ("index.html", "Home", "Pagelyn: a PDF reader without the clutter"),
    ("downloads.html", "Downloads", "Download Pagelyn"),
    ("about.html", "About us", "About Pagelyn"),
    ("terms.html", "Terms", "Terms and conditions"),
    ("privacy.html", "Privacy", "Privacy policy"),
]


def icon(paths: str) -> str:
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>')


I_DOWNLOAD = icon('<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/>')
I_STORE = icon('<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/>')
I_BOX = icon('<path d="M21 8 12 3 3 8v8l9 5 9-5Z"/><path d="m3 8 9 5 9-5"/><path d="M12 13v8"/>')
I_MENU = icon('<path d="M4 7h16M4 12h16M4 17h16"/>')


def play_btn(cls="btn btn-primary"):
    return (f'<a class="{cls}" href="{PLAY}" data-play>{I_STORE}'
            '<span data-play-label>Get it on Google Play</span></a>')


def apk_btn(cls="btn btn-outline"):
    return (f'<a class="{cls}" href="downloads.html#apk" data-gh="releases">{I_DOWNLOAD}'
            '<span>Download the APK</span></a>')


def page(file, title, desc, body, page_no, label=None):
    label = label or dict((f, l) for f, l, _ in PAGES)[file]
    counter = f"{label}<br>Page {page_no} of {len(PAGES)}" if page_no else label
    nav = "\n".join(
        f'        <a href="{f}"{" aria-current=\"page\"" if f == file else ""}>{l}</a>'
        for f, l, _ in PAGES[:3])
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#0F4C4A">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Pagelyn">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="assets/img/og-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
  <link rel="preload" href="assets/fonts/Figtree-Regular.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/Fraunces-SemiBold.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="index.html" aria-label="Pagelyn home">
        <img class="logo-light" src="assets/img/pagelyn-logo.svg" alt="Pagelyn" width="88" height="30">
        <img class="logo-dark" src="assets/img/pagelyn-logo-reverse.svg" alt="Pagelyn" width="88" height="30">
        <span class="brand-page">{counter}</span>
      </a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{I_MENU}Menu</button>
      <nav class="nav" id="site-nav" aria-label="Main">
{nav}
      </nav>
      <a class="btn btn-primary btn-small header-cta" href="downloads.html">Get Pagelyn</a>
    </div>
    <div class="progress" aria-hidden="true"></div>
  </header>

  <main id="main">
{body}
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <div>
        <img class="logo-light" src="assets/img/pagelyn-logo.svg" alt="Pagelyn" width="82" height="28">
        <img class="logo-dark" src="assets/img/pagelyn-logo-reverse.svg" alt="Pagelyn" width="82" height="28">
        <p>A free, open-source PDF reader for Android.</p>
        <p class="copyright">{COPYRIGHT}</p>
        <p>Published by <a href="{WEBSITE}">{PUBLISHER}</a> · {COMPANY}, company number {COMPANY_NO}.</p>
        <p>Pagelyn and the Pagelyn logo are trademarks of Bimsara Kumarasinghe.</p>
      </div>
      <div>
        <h2>Pages</h2>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="downloads.html">Downloads</a></li>
          <li><a href="about.html">About us</a></li>
        </ul>
      </div>
      <div>
        <h2>Legal and code</h2>
        <ul>
          <li><a href="terms.html">Terms and conditions</a></li>
          <li><a href="privacy.html">Privacy policy</a></li>
          <li><a href="about.html#credits" data-gh="repo">Source code</a></li>
          <li><a href="mailto:{EMAIL}">Contact</a></li>
          <li><a href="{WEBSITE}">{PUBLISHER}</a></li>
        </ul>
      </div>
    </div>
  </footer>
  <script src="assets/js/site.js" defer></script>
</body>
</html>
"""


# ------------------------------------------------------------------ Home
HOME = f"""    <section class="desk" aria-labelledby="hero-title">
      <div class="wrap hero">
        <div class="sheet">
          <div class="sheet-head" aria-hidden="true"><span>Pagelyn for Android</span><span>Version 1.0</span></div>
          <h1 id="hero-title">Read without the clutter.</h1>
          <p class="hero-lede">Most PDF readers arrive with <span class="strike">ads</span>, <span class="strike">sign-ups</span>, <span class="strike">trackers</span> and <span class="strike">upsells</span>. Pagelyn arrives with <span class="mark">your documents</span>, and nothing else.</p>
          <div class="hero-actions">
            {play_btn()}
            {apk_btn()}
          </div>
          <p class="hero-meta">Free and open source · Android 8.0 or newer · No permissions needed</p>
        </div>
        <div class="phone">
          <picture>
            <source srcset="assets/img/03-reader-dark.webp" media="(prefers-color-scheme: dark)">
            <img src="assets/img/03-reader-light.webp" width="720" height="1520" alt="Pagelyn showing page 3 of an annual report, with a bar chart and the reading toolbar">
          </picture>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="features-title">
      <div class="wrap">
        <p class="kicker">What it does</p>
        <h2 id="features-title">Everything a reader needs. Nothing it doesn't.</h2>
        <p class="intro">Pagelyn opens the PDFs you already have: from your files, from email, from any app that can share one.</p>

        <div class="features">
          <article class="feature">
            <div class="phone"><img src="assets/img/04-contents.webp" width="720" height="1520" loading="lazy" alt="The contents panel listing the chapters of a report, with tabs for pages and bookmarks"></div>
            <div>
              <h3>Find your place in seconds</h3>
              <p>Jump through long documents by chapter, by page or by your own bookmarks. Pagelyn remembers where you stopped in every file.</p>
              <ul class="ticks">
                <li>Table of contents, page grid and bookmarks</li>
                <li>Search the whole document, with every match highlighted</li>
                <li>Pinch or double-tap to zoom, and go to any page</li>
              </ul>
            </div>
          </article>

          <article class="feature">
            <div class="phone"><img src="assets/img/07-select.webp" width="720" height="1520" loading="lazy" alt="A sentence selected on a page, with highlight colours and buttons for underline, strike, copy and share"></div>
            <div>
              <h3>Mark it up, keep it in the file</h3>
              <p>Highlight, underline or strike through text. Your marks are saved into the PDF as standard annotations, so they show up in other PDF apps too.</p>
              <ul class="ticks">
                <li>Highlights in four colours</li>
                <li>Undo, or tap a mark to remove it</li>
                <li>Save to the original or save a copy</li>
              </ul>
              <div class="swatches" aria-hidden="true">
                <span style="background:#F6D36B"></span><span style="background:#A9D9B8"></span><span style="background:#F4B6C6"></span><span style="background:#AFCDEB"></span>
              </div>
            </div>
          </article>

          <article class="feature">
            <div class="phone"><img src="assets/img/05-reading-reflow.webp" width="720" height="1520" loading="lazy" alt="Reflow mode showing the report's text as plain paragraphs, with the reading settings panel open"></div>
            <div>
              <h3>Easy on your eyes</h3>
              <p>Read in Light, Sepia or Dark, with pages tinted to match. On a small screen, reflow mode turns a page into plain text you can resize.</p>
              <ul class="ticks">
                <li>Three reading themes</li>
                <li>Reflow mode with adjustable text size</li>
                <li>Full-screen reading and keep-screen-on</li>
              </ul>
            </div>
          </article>
        </div>

        <div class="more">
          <div><h3>Open from anywhere</h3><p>The file picker, “Open with” and “Share” from other apps.</p></div>
          <div><h3>Your library</h3><p>Recent files, favourites and folders, with thumbnails.</p></div>
          <div><h3>Share and print</h3><p>Send a PDF to any app, or print it with Android's print service.</p></div>
          <div><h3>Locked PDFs</h3><p>Password-protected files open after you enter the password.</p></div>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="privacy-title">
      <div class="wrap props-wrap">
        <div>
          <p class="kicker">Privacy</p>
          <h2 id="privacy-title">Nothing leaves your phone.</h2>
          <p class="intro">Pagelyn can't send your files anywhere: it doesn't have permission to use the internet. You can check this in Android's app info, or read it in the source code.</p>
          <a href="privacy.html">Read the privacy policy</a>
        </div>
        <div class="props" role="group" aria-label="Pagelyn app properties">
          <div class="props-title"><img src="assets/img/pagelyn-mark.svg" alt="" width="22" height="25">Pagelyn 1.0 · Properties</div>
          <dl>
            <dt>Permissions</dt><dd class="none">None</dd>
            <dt>Internet access</dt><dd class="none">None</dd>
            <dt>Account</dt><dd class="none">Not needed</dd>
            <dt>Ads and analytics</dt><dd class="none">None</dd>
            <dt>Licence</dt><dd>Apache 2.0</dd>
            <dt>PDF engine</dt><dd>Rust + PDFium</dd>
            <dt>Works on</dt><dd>Android 8.0 and newer</dd>
          </dl>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="open-title">
      <div class="wrap cols">
        <div>
          <p class="kicker">Open source</p>
          <h2 id="open-title">Read the code, too.</h2>
        </div>
        <div>
          <p>Pagelyn's PDF engine is written in Rust on top of PDFium, the same open-source engine used in Chromium. The Android app is written in Kotlin. All of it is published under the Apache License 2.0.</p>
          <p><a href="about.html#credits" data-gh="repo">Browse the source code</a> · <a href="about.html#credits" data-gh="issues">Report a problem</a></p>
        </div>
      </div>
    </section>

    <section class="band" aria-labelledby="cta-title">
      <div class="wrap">
        <div>
          <h2 id="cta-title">Your documents, nothing else.</h2>
          <p>Free on Android 8.0 and newer.</p>
        </div>
        <a class="btn btn-primary" href="downloads.html">{I_DOWNLOAD}<span>See download options</span></a>
      </div>
    </section>"""

# ------------------------------------------------------------------ Downloads
DOWNLOADS = f"""    <div class="wrap page-head">
      <h1>Download Pagelyn</h1>
      <p>Pagelyn is free. Get it from Google Play for automatic updates, or download the APK directly.</p>
    </div>

    <div class="wrap sources">
      <section class="source recommended" aria-labelledby="play-title" data-play-card>
        <span class="tag tag-brand" data-play-tag>Recommended</span>
        <h2 id="play-title">Google Play</h2>
        <p>The easiest way to install and keep Pagelyn up to date.</p>
        <ul class="ticks"><li>Updates install automatically</li><li>Smallest download for your phone</li></ul>
        {play_btn()}
      </section>

      <section class="source" id="apk" aria-labelledby="apk-title" data-apk-card>
        <span class="tag">Direct download</span>
        <h2 id="apk-title">APK from GitHub</h2>
        <p>For phones without Google Play. You install updates yourself.</p>
        <ul class="ticks"><li>Signed release builds</li><li>Every version and its changes on one page</li></ul>
        <a class="btn btn-outline" href="#install-apk" data-gh="releases">{I_DOWNLOAD}<span>Latest release</span></a>
      </section>

      <section class="source" aria-labelledby="fdroid-title">
        <span class="tag" data-fdroid-status>In progress</span>
        <h2 id="fdroid-title">F-Droid</h2>
        <p>F-Droid builds every app from its source code. We're preparing Pagelyn's build for it.</p>
        <ul class="ticks"><li>Built by F-Droid from source</li><li>Updates through the F-Droid app</li></ul>
        <a class="btn btn-outline" aria-disabled="true" data-fdroid>{I_BOX}<span data-fdroid-label>Coming to F-Droid</span></a>
      </section>
    </div>

    <section class="section" aria-labelledby="before-title">
      <div class="wrap cols">
        <div>
          <h2 id="before-title">Before you install</h2>
          <dl class="req">
            <dt>Android</dt><dd>8.0 (Oreo) or newer</dd>
            <dt>Phone type</dt><dd>ARM (almost all phones) or x86_64</dd>
            <dt>Space</dt><dd>About 10 MB once installed</dd>
            <dt>Permissions</dt><dd>None</dd>
          </dl>
        </div>
        <div id="install-apk">
          <h2>Installing the APK</h2>
          <ol class="steps">
            <li>Open the latest release on GitHub from your phone and tap the <code>.apk</code> file to download it.</li>
            <li>Open the downloaded file. If Android asks, allow your browser or file manager to install unknown apps.</li>
            <li>Tap <strong>Install</strong>. Afterwards you can switch the unknown-apps setting off again.</li>
          </ol>
          <p>An APK installed this way can't be updated from Google Play, and the other way round. To switch, uninstall Pagelyn first.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="verify-title">
      <div class="wrap cols">
        <div>
          <h2 id="verify-title">Check that an APK is genuine</h2>
          <p>Every official APK is signed with the same key. Its fingerprint is printed in the notes of each GitHub release. Compare it with the APK you downloaded:</p>
        </div>
        <div>
<pre><code>apksigner verify --print-certs Pagelyn-1.0.0.apk</code></pre>
          <p>The line <code>Signer #1 certificate SHA-256 digest</code> must match the fingerprint in the release notes. If it doesn't, delete the file and don't install it.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="changes-title">
      <div class="wrap cols">
        <h2 id="changes-title">What's new</h2>
        <div class="changelog">
          <h3>Version 1.0.0 <time datetime="2026-11">November 2026</time></h3>
          <p>The first release.</p>
          <ul class="ticks">
            <li>Library with recent files, favourites and folders</li>
            <li>Reader with zoom, contents, page grid, bookmarks and search</li>
            <li>Highlight, underline and strikethrough, saved into the PDF</li>
            <li>Light, Sepia and Dark themes, and reflow mode</li>
            <li>Save a copy, share and print; password-protected PDFs</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="build-title">
      <div class="wrap cols">
        <h2 id="build-title">Build it yourself</h2>
        <div>
          <p>Pagelyn's full source code, build scripts and instructions are on GitHub. You'll need the Android SDK, the Android NDK and Rust.</p>
          <p><a href="about.html#credits" data-gh="readme">Read the build guide</a></p>
        </div>
      </div>
    </section>"""

# ------------------------------------------------------------------ About
ABOUT = f"""    <div class="wrap page-head">
      <h1>About us</h1>
      <p>Pagelyn started with a simple question: why does opening a PDF on a phone so often come with ads, sign-in screens and permission requests?</p>
    </div>

    <section class="section" aria-labelledby="believe-title">
      <div class="wrap">
        <h2 id="believe-title" class="visually-hidden">What we believe</h2>
        <div class="principles">
          <div>
            <h3>Your files stay yours</h3>
            <p>A reader only needs to read. Pagelyn has no internet access, no account and no analytics, so your documents never leave your phone.</p>
          </div>
          <div>
            <h3>Calm by default</h3>
            <p>No pop-ups, no upgrade prompts, no badges asking for attention. Open a file and the page is all you see.</p>
          </div>
          <div>
            <h3>Open, so you can check</h3>
            <p>Every line of Pagelyn is public under the Apache License 2.0. You don't have to take our word for any of this.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="who-title">
      <div class="wrap cols">
        <h2 id="who-title">Who makes Pagelyn</h2>
        <div>
          <p>Pagelyn is designed and developed by <strong>Bimsara Kumarasinghe</strong> and published by <strong><a href="{WEBSITE}">{PUBLISHER}</a></strong> under <strong>{COMPANY}</strong>.</p>
          <p>Questions, ideas or press enquiries: <a href="mailto:{EMAIL}">{EMAIL}</a>.<br>
          Found a bug? <a href="mailto:{EMAIL}" data-gh="issues">Open an issue on GitHub</a>.</p>
          <dl class="req company">
            <dt>Publisher</dt><dd>{PUBLISHER}</dd>
            <dt>Company</dt><dd>{COMPANY}</dd>
            <dt>Company number</dt><dd>{COMPANY_NO}</dd>
            <dt>Registered office</dt><dd>{ADDRESS_HTML}</dd>
            <dt>Website</dt><dd><a href="{WEBSITE}">kileai.com</a></dd>
            <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
          </dl>
        </div>
      </div>
    </section>

    <section class="section" id="credits" aria-labelledby="credits-title">
      <div class="wrap cols">
        <div>
          <h2 id="credits-title">Built with open source</h2>
          <p>Pagelyn stands on the work of these projects. Their full licences are in the app under Settings → About → Open-source licences.</p>
          <p><a href="about.html#credits" data-gh="repo">Pagelyn's source code on GitHub</a></p>
        </div>
        <ul class="credits">
          <li>PDFium<span>PDF rendering · BSD-3-Clause</span></li>
          <li>pdfium-render<span>Rust bindings · MIT or Apache-2.0</span></li>
          <li>Rust and its crates<span>Engine · MIT or Apache-2.0</span></li>
          <li>Kotlin, AndroidX, Jetpack Compose<span>App · Apache-2.0</span></li>
          <li>Fraunces, Figtree, Literata<span>Typefaces · SIL Open Font License 1.1</span></li>
          <li>Lucide<span>Icons · ISC</span></li>
        </ul>
      </div>
    </section>

    <section class="section" aria-labelledby="tm-title">
      <div class="wrap cols">
        <h2 id="tm-title">Name and logo</h2>
        <div>
          <p>The code is free to reuse under its licence. The name “Pagelyn” and the Pagelyn logo are trademarks of Bimsara Kumarasinghe and are not covered by it. If you publish a modified version, please give it your own name and icon.</p>
        </div>
      </div>
    </section>"""


# ------------------------------------------------------------------ Legal helpers
def legal(title, intro, sections):
    toc = "\n".join(f'          <li><a href="#{sid}">{h}</a></li>' for sid, h, _ in sections)
    body = "\n".join(f'        <h2 id="{sid}">{i}. {h}</h2>\n{t}' for i, (sid, h, t) in enumerate(sections, 1))
    return f"""    <div class="wrap page-head">
      <h1>{title}</h1>
      <p>{intro}</p>
      <p class="updated">Last updated {UPDATED}</p>
    </div>

    <div class="wrap doc">
      <nav class="toc" aria-label="On this page">
        <p>On this page</p>
        <ol>
{toc}
        </ol>
      </nav>
      <article class="prose">
{body}
      </article>
    </div>"""


def p(*paras):
    return "\n".join(f"        <p>{x}</p>" for x in paras)


def ul(*items):
    return "        <ul>\n" + "\n".join(f"          <li>{x}</li>" for x in items) + "\n        </ul>"


MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

# ------------------------------------------------------------------ Terms
TERMS = legal(
    "Terms and conditions",
    "These terms cover the Pagelyn app and this website. They are short, and we've tried to write them plainly.",
    [
        ("about", "Who we are", p(
            f"Pagelyn is developed by Bimsara Kumarasinghe and published by {ENTITY} (“we”, “us”). "
            f"Our registered office is {', '.join(ADDRESS)}. "
            "By installing or using Pagelyn, or using this website, you agree to these terms. If you don't agree, please don't use them.")),
        ("licence", "Your licence to use Pagelyn", p(
            "Pagelyn is free, open-source software released under the "
            '<a href="https://www.apache.org/licenses/LICENSE-2.0">Apache License 2.0</a>. '
            "You may use, copy, modify and share it under that licence. Parts of Pagelyn come from other open-source projects and are covered by their own licences, listed in the app under Settings → About → Open-source licences.",
            "If anything in these terms conflicts with the Apache License for the source code, the Apache License wins.")),
        ("trademarks", "Our name and logo", p(
            "The name “Pagelyn” and the Pagelyn logo are trademarks of Bimsara Kumarasinghe. The open-source licence does not give you the right to use them. "
            "If you publish a modified version of Pagelyn, give it a different name and icon, and don't suggest that it comes from us.")),
        ("documents", "Your documents", p(
            "Pagelyn works only with files you choose to open. You are responsible for those files and for what you do with them, including any changes you save into them.") + "\n" + ul(
            "Only open, change or share documents you have the right to use.",
            "Don't use Pagelyn to forge or alter official, legal or government documents, or to remove watermarks or other marks of ownership from documents where that is not allowed.",
            "Keep backups of important files. When you save, your changes are written into the PDF itself.")),
        ("use", "Acceptable use", p(
            "Don't use Pagelyn or this website for anything unlawful, or to infringe anyone else's rights. "
            "Don't pass off a modified version of Pagelyn as the official app.")),
        ("sources", "Where to get Pagelyn", p(
            "The official sources are Google Play, the releases page of Pagelyn's GitHub repository and, once listed, F-Droid. "
            "We can't vouch for copies from anywhere else. You can check that an APK is genuine by following the steps on the "
            '<a href="downloads.html#verify-title">Downloads page</a>.')),
        ("warranty", "No warranty", p(
            "Pagelyn is provided “as is”, free of charge, without warranties of any kind, express or implied, including that it will be error-free, "
            "fit for a particular purpose, or that it will display every PDF correctly. This matches the Apache License 2.0.")),
        ("liability", "Limits of our liability", p(
            "As far as the law allows, we are not liable for any loss or damage arising from your use of Pagelyn or this website, including loss of data, "
            "damaged or changed files, or lost profits.",
            "Nothing in these terms limits liability that cannot be limited by law, such as liability for fraud, or for death or personal injury caused by negligence, "
            "and nothing here affects your statutory rights as a consumer.")),
        ("changes", "Changes", p(
            "We may update Pagelyn, add or remove features, or stop offering it. We may also update these terms; the new version will be posted on this page "
            "with a new date. If you keep using Pagelyn after a change, the updated terms apply.")),
        ("law", "Governing law", p(
            "These terms are governed by the laws of England and Wales. If you live elsewhere, you keep any protection that the mandatory laws of your country give you.")),
        ("contact", "Contact", p(f"Questions about these terms: {MAIL}.")),
    ])

# ------------------------------------------------------------------ Privacy
PRIVACY = legal(
    "Privacy policy",
    "This policy explains what happens to your information when you use the Pagelyn app and this website.",
    [
        ("summary", "The short version", '        <div class="summary">\n' + p(
            "<strong>The Pagelyn app does not collect, store, share or sell any personal data.</strong> Your files never leave your phone. "
            "This website uses no cookies, no analytics and no third-party scripts or fonts.") + "\n        </div>"),
        ("who", "Who we are", p(
            f"Pagelyn is developed by Bimsara Kumarasinghe and published by {ENTITY} (“we”). "
            f"{COMPANY} is responsible for this policy. Our registered office is {', '.join(ADDRESS)}. "
            f"You can contact us about privacy at {MAIL}.")),
        ("app", "The Pagelyn app", ul(
            "<strong>No internet access.</strong> The app does not request Android's internet permission, so it cannot send anything anywhere.",
            "<strong>No accounts, ads, analytics or crash reporting.</strong> Pagelyn contains no advertising or tracking code.",
            "<strong>Only the files you choose.</strong> Pagelyn opens only the files and folders you pick in Android's file picker or send to it from another app.",
            "<strong>What stays on your phone.</strong> To show your library, Pagelyn keeps the list of files you opened, their thumbnails, reading positions, bookmarks and favourites, and a working copy of each open document. This stays in the app's private storage and is deleted when you uninstall Pagelyn.",
            "<strong>Your changes.</strong> Highlights and other mark-up are written into your PDF files, on your phone, when you save.")),
        ("backups", "Backups", p(
            "If Android backup is turned on, Android may include Pagelyn's settings and library list in your own Google backup. Documents and working copies are excluded. "
            "You control this in your phone's backup settings.")),
        ("sharing", "Sharing and printing", p(
            "When you choose to share or print a document, Android passes it to the app or printer you pick. What happens after that is governed by that app or service, not by Pagelyn.")),
        ("website", "This website", p(
            "This website is a set of static pages. It sets no cookies, runs no analytics and loads no fonts, scripts or images from other companies.",
            "It is hosted on GitHub Pages. To deliver and protect the site, GitHub may process technical information such as your IP address. "
            'See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub Privacy Statement</a> for details.',
            "If you email us, we use your email address and message only to reply to you.")),
        ("stores", "App stores", p(
            "If you install Pagelyn from Google Play or F-Droid, that store handles your download under its own privacy policy. "
            "Google Play may give developers anonymous install and crash statistics; Pagelyn itself sends nothing.")),
        ("children", "Children", p(
            "Pagelyn is a general-audience app. It does not collect information from anyone, including children.")),
        ("rights", "Your rights", p(
            "Because the app collects no personal data, we hold nothing about you to access, correct or delete. "
            "If you have emailed us, you can ask us to delete that correspondence at any time.")),
        ("changes", "Changes to this policy", p(
            "If this policy changes, the new version will be published on this page with a new date.")),
    ])

NOT_FOUND = """    <div class="wrap page-head">
      <h1>This page isn't in the document.</h1>
      <p>The address may be mistyped, or the page has moved. <a href="index.html">Go to the home page</a> or <a href="downloads.html">download Pagelyn</a>.</p>
    </div>"""

DESCS = {
    "index.html": "Pagelyn is a free, open-source PDF reader for Android. Works offline, no ads, no account, no tracking, no permissions.",
    "downloads.html": "Download Pagelyn for Android from Google Play or as an APK from GitHub. Free and open source.",
    "about.html": "Why Pagelyn exists, who makes it, and the open-source projects it is built on.",
    "terms.html": "Terms and conditions for the Pagelyn app and website.",
    "privacy.html": "Pagelyn collects no personal data. Read how the app and website handle your information.",
}
BODIES = {"index.html": HOME, "downloads.html": DOWNLOADS, "about.html": ABOUT, "terms.html": TERMS, "privacy.html": PRIVACY}

if __name__ == "__main__":
    for n, (f, _label, title) in enumerate(PAGES, 1):
        t = title if f == "index.html" else f"{title} · Pagelyn"
        (OUT / f).write_text(page(f, t, DESCS[f], BODIES[f], n))
    # GitHub Pages serves 404.html at any missing address, so relative links need a base.
    base = ("<script>(function(){var s=location.pathname.split('/').filter(Boolean);"
            "var b=location.hostname.endsWith('.github.io')&&s.length?'/'+s[0]+'/':'/';"
            "document.write('<base href=\\''+b+'\\'>');})();</script>")
    html404 = page("404.html", "Page not found · Pagelyn", "This page could not be found.", NOT_FOUND, 0, label="Page not found")
    (OUT / "404.html").write_text(html404.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n  ' + base, 1))
    (OUT / ".nojekyll").write_text("")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n")
    if EMAIL.endswith("@example.com"):
        print("Note: contact address is the placeholder hello@example.com. Set PAGELYN_CONTACT_EMAIL and run again.")
    print(f"Website written to {OUT}")
