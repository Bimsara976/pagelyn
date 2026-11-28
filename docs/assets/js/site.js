/*
 * Pagelyn website settings. Edit these three lines; nothing else needs changing.
 *
 * github   – "owner/repo" of the Pagelyn source code. Leave empty to work it out from the
 *            GitHub Pages address (for example bimsara.github.io/pagelyn → bimsara/pagelyn).
 * playLive – set to true once Pagelyn is published on Google Play.
 * fdroid   – the F-Droid page address once Pagelyn is listed there, otherwise "".
 */
const PAGELYN = {
  github: "",
  playLive: false,
  fdroid: ""
};

(function () {
  "use strict";

  // Mobile menu
  const btn = document.querySelector(".menu-btn");
  const nav = document.getElementById("site-nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      const open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", String(open));
    });
  }

  // GitHub links
  function repo() {
    if (PAGELYN.github) return PAGELYN.github;
    const host = location.hostname;
    if (!host.endsWith(".github.io")) return "";
    const owner = host.slice(0, -".github.io".length);
    const first = location.pathname.split("/").filter(Boolean)[0];
    const project = first && !first.endsWith(".html") ? first : host;
    return owner + "/" + project;
  }
  const r = repo();
  const paths = { repo: "", releases: "/releases/latest", issues: "/issues", readme: "#readme" };
  document.querySelectorAll("[data-gh]").forEach(function (a) {
    if (!r) return;
    a.href = "https://github.com/" + r + (paths[a.dataset.gh] || "");
  });

  // Google Play: shown as "coming soon" until playLive is true. Meanwhile the APK
  // button next to it becomes the main button.
  document.querySelectorAll("[data-play]").forEach(function (a) {
    if (PAGELYN.playLive) return;
    a.setAttribute("aria-disabled", "true");
    a.removeAttribute("href");
    a.classList.replace("btn-primary", "btn-outline");
    const label = a.querySelector("[data-play-label]");
    if (label) label.textContent = "Google Play: coming soon";
    const apk = a.parentElement && a.parentElement.querySelector("[data-gh='releases']");
    if (apk) {
      apk.classList.replace("btn-outline", "btn-primary");
      a.parentElement.insertBefore(apk, a);
    }
  });

  // Downloads page: until Play is live, recommend the APK card instead
  if (!PAGELYN.playLive) {
    const playCard = document.querySelector("[data-play-card]");
    const apkCard = document.querySelector("[data-apk-card]");
    if (playCard && apkCard) {
      playCard.classList.remove("recommended");
      const tag = playCard.querySelector("[data-play-tag]");
      if (tag) { tag.textContent = "Coming soon"; tag.classList.remove("tag-brand"); }
      apkCard.classList.add("recommended");
      const apkBtn = apkCard.querySelector(".btn");
      if (apkBtn) apkBtn.classList.replace("btn-outline", "btn-primary");
    }
  }

  // F-Droid
  document.querySelectorAll("[data-fdroid]").forEach(function (a) {
    if (PAGELYN.fdroid) {
      a.href = PAGELYN.fdroid;
      a.removeAttribute("aria-disabled");
      const label = a.querySelector("[data-fdroid-label]");
      if (label) label.textContent = "Get it on F-Droid";
    }
  });
  document.querySelectorAll("[data-fdroid-status]").forEach(function (el) {
    if (PAGELYN.fdroid) el.textContent = "Available";
  });
})();
