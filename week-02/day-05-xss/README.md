# Day 5 — Cross-Site Scripting (XSS)

## Learning objectives

- Distinguish stored, reflected, and DOM-based XSS by data flow.
- Compare `innerHTML` with `textContent` for untrusted text.
- Explain context-aware output encoding and safe DOM APIs.
- Identify the limitations of browser-side demonstrations.

## Core concepts

Cross-site scripting (XSS) is a class of injection flaw in which untrusted content is interpreted as active browser content in a victim's origin.

- **Stored XSS:** untrusted content is persisted and later rendered to users.
- **Reflected XSS:** request data is included in a response without safe handling.
- **DOM-based XSS:** client-side code reads an untrusted source and passes it to an unsafe sink, changing the document in the browser.

`innerHTML` parses assigned strings as HTML. `textContent` treats a string as text. For plain user-provided text, `textContent` is generally the safer API. When an application intentionally supports rich HTML, it needs a well-maintained sanitizer and carefully defined policy; generic encoding must match the output context (HTML text, attribute, URL, JavaScript, and so on).

## Tools and environment

- **Reported environment:** Kali Linux in VirtualBox.
- **Reported activity:** Created a local HTML XSS practice lab and compared `innerHTML` with `textContent`.
- No HTML file, browser version, screenshot, or exact input was supplied. The benign snippets below are illustrative and do not execute script.

## Practical exercises performed

The learner reported observing HTML rendering versus plain-text rendering in a local practice file and studying stored, reflected, and DOM-based XSS. No specific payload or browser output is claimed here.

## Commands and code examples

The following JavaScript uses benign markup as a local teaching example:

```javascript
const sample = "<strong>Example text</strong>";

const htmlTarget = document.querySelector("#html-output");
const textTarget = document.querySelector("#text-output");

if (htmlTarget && textTarget) {
  htmlTarget.innerHTML = sample;
  textTarget.textContent = sample;
}
```

With this literal, `innerHTML` renders the word “Example text” in bold, while `textContent` displays the angle-bracket markup as text. This is an instructional behavior comparison, not a claim about a supplied lab file.

An optional local file can be opened in a browser by selecting it directly. If serving it locally, this representative command runs Python's basic server bound to loopback:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

**What:** Serves files from the current directory on local port 8000. **Why:** Preview a static local exercise. **When:** In a disposable directory with no sensitive files. **Expected behavior:** The browser can request files from loopback while the server is running; this is not a production server and the command was not reported as used in this exercise.

## Expected observations

When the sample string is assigned to `innerHTML`, the browser parses its markup. When assigned to `textContent`, it is rendered as literal text. This comparison illustrates why the choice of DOM sink matters; it does not establish that a complete application is vulnerable or safe.

## Security implications

XSS can allow attacker-controlled script or markup to act in a user's application origin, potentially affecting confidentiality, integrity, or user actions. Impact depends on the application, browser controls, data, and session design. `HttpOnly` can reduce direct script access to a cookie but does not eliminate other XSS impact.

## Defensive recommendations

- Prefer `textContent`, framework auto-escaping, and safe DOM APIs for untrusted text.
- Encode output for the exact context; avoid building markup with untrusted strings.
- If rich HTML is a requirement, apply a maintained allowlist sanitizer.
- Use Content Security Policy as defense in depth, not as a substitute for safe rendering.
- Validate URLs and avoid dangerous DOM sinks; test stored, reflected, and DOM data flows.

## What I learned

The reported local comparison showed the difference between parsing content as HTML and inserting it as text. Safe output handling must be chosen at the point where data enters a browser context.

## Limitations and lessons learned

No actual lab HTML or input was supplied, and the benign example intentionally contains no executable script. A simple local page does not test server-side storage, framework behavior, browser policy, or a full application's data flow.

## Suggested future exercises

In a local page, trace a benign user-controlled string from input to output and compare safe text rendering with a maintained sanitizer for an explicit rich-text use case. Keep demonstrations local and avoid collecting real user data.
