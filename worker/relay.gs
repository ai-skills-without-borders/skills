// AI Skills Without Borders: Google Apps Script relay for the website forms.
//
// Some institutional networks block workers.dev (and new addresses on other free hosts), so the Share
// page can't reach the Worker. script.google.com is almost never blocked, so the page posts here and
// this script passes the submission on to the Worker unchanged and returns the Worker's answer.
//
// Setup (once): script.google.com → New project → paste this file → Deploy → New deployment →
// type Web app, Execute as: Me, Who has access: Anyone → Deploy. Put the /exec address in
// config.yaml → web_forms.endpoint.

const WORKER = "https://asb-forms.amit-shraga.workers.dev/submit";
const SITE_ORIGIN = "https://ai-skills-without-borders.github.io";

function doPost(e) {
  const body = (e && e.postData && e.postData.contents) || "";
  let out;
  try {
    const r = UrlFetchApp.fetch(WORKER, {
      method: "post",
      contentType: "application/json",
      payload: body,
      headers: { "X-ASB-Relay": "apps-script", "X-ASB-Origin": SITE_ORIGIN },
      muteHttpExceptions: true,
    });
    out = r.getContentText();
    JSON.parse(out); // the Worker always answers JSON; anything else is an outage
  } catch (err) {
    out = JSON.stringify({ error: "The submission couldn't be sent just now. Please try again later, or send it by email." });
  }
  return ContentService.createTextOutput(out).setMimeType(ContentService.MimeType.JSON);
}

function doGet() {
  return ContentService.createTextOutput(JSON.stringify({ ok: true, relay: "AI Skills Without Borders forms" }))
    .setMimeType(ContentService.MimeType.JSON);
}
