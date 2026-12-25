# Website analytics (Google Analytics 4)

Analytics is **off** until a measurement ID is added. Nothing loads and nothing is counted before then.

## Why GA4

GA4 is free and covers everything on the wish list: visitors, sessions, new vs returning, countries, regions and cities, traffic sources, engagement time and custom events. The trade-off is that it uses cookies, so under GDPR and section 205 of the Finnish Act on Electronic Communications Services it needs consent first. The site therefore shows a consent banner, and **GA4 is not loaded at all until a visitor clicks "Allow analytics"**. Visitors who decline are not counted, so the numbers are lower than real traffic.

## How it is built

| File | Role |
|---|---|
| `src/content/analytics.json` | The only settings: on/off switch, measurement ID, which addresses count as the live site. Also editable in the admin under "Website analytics". |
| `assets/js/analytics.js` | Consent banner logic, loading GA4 after consent, and the events below |
| `src/templates/base.html` | The banner and the "Cookie settings" footer link (only rendered when an ID is set) |
| `assets/js/contact.js` | Tells analytics which step of the brief was reached and that a brief was sent, never the answers |
| `src/pages/*/privacy.html` | The analytics section of the privacy notice appears automatically when an ID is set |

Safety rules built in:

- No ID, an invalid ID, or `"enabled": false`: no banner, no script, no cookies.
- Only the addresses in `production_hosts` are tracked. Localhost and previews never are.
- Advertising features and Google signals are switched off in the code.
- Events never contain names, email addresses, phone numbers, the address of an email link, or form answers.
- Declining later ("Cookie settings" in the footer) deletes the `_ga` cookies.
- The measurement ID is a public identifier meant for websites. No secret keys are used anywhere.

## Events

| Event | When | Extra detail sent |
|---|---|---|
| `page_view`, `session_start`, `first_visit`, `user_engagement`, `scroll` | Automatic in GA4 | |
| `section_view` | A homepage section is at least a third on screen (services, ai-first, security, work, architecture, clients, finland, approach, about, contact) | `section` |
| `contact_cta_click` | Any link to the contact page | `link_location` (header, page, footer) |
| `booking_click` | "Book a call" (Google Calendar) | `link_location` |
| `email_click` | Any email link | `link_location` only |
| `phone_click` | Any phone link | `link_location` only |
| `linkedin_click` | LinkedIn links | `link_location` |
| `case_study_click` | Links to a case study | `case_study` (page name) |
| `file_download` | CV or capability statement PDF | `file_name` |
| `enquiry_step` | Moving to the next step of the project brief | `step` |
| `generate_lead` | A project brief was sent successfully | `form: project_enquiry` |

Newsletter events belong to the separate Plus 545 site, not this one.

## Setup (about 15 minutes, needs your Google account)

1. Go to https://analytics.google.com, create an account and a **property** (time zone Finland, currency EUR), then a **Web data stream** for `https://pneha1234.github.io` (later `https://nehapandey.fi`).
2. Copy the **Measurement ID** (looks like `G-XXXXXXXXXX`). Paste it into `src/content/analytics.json` (or the admin, "Website analytics") and save. The site rebuilds in about a minute.
3. In GA4 **Admin → Data collection and modification → Data retention**: set event data retention to **2 months**. The privacy notice says 2 months, so this must match.
4. **Admin → Data collection**: leave Google signals **off**. **Admin → Data streams → your stream → Enhanced measurement**: keep page views and scrolls on. Turn **form interactions off** (the brief sends its own events).
5. **Admin → Events**: once each event has happened at least once, mark `generate_lead` (and optionally `booking_click`, `email_click`) as **Key events** so they show as conversions.
6. **Admin → Custom definitions**: add event-scoped custom dimensions `section`, `link_location`, `case_study`, `step` so they can be used in reports.
7. Check it works: open the live site, click "Allow analytics", then look at **Reports → Realtime**. You should see yourself within a minute. Until you have seen this, treat tracking as not working.
8. Optional: in **Admin → Data filters**, add an internal traffic filter for your own IP so your visits aren't counted.

To turn analytics off: untick "enabled" in the admin (or set `"enabled": false`), or clear the ID.

## Reading the reports

| Question | Where in GA4 |
|---|---|
| Visitors today / this week | **Reports → Realtime** for now; **Reports → Engagement → Overview** with the date picker set to Today or Last 7 days |
| Monthly visitors | **Reports → Engagement → Overview**, date picker "Last 28 days" or a calendar month. "Active users" ≈ unique visitors |
| New vs returning | **Reports → Retention**, or **Explore → Free form** with dimension "New / established" |
| Where visitors come from | **Reports → Acquisition → Traffic acquisition**. "Organic Search" = Google, "Direct", "Referral" (other sites), "Organic Social" (LinkedIn and others). Change the dimension to "Session source" to see linkedin.com by name |
| Countries and cities | **Reports → User attributes → Demographic details**, switch between Country, Region and City |
| Popular pages | **Reports → Engagement → Pages and screens** |
| Engagement time | **Reports → Engagement → Overview** ("Average engagement time per active user") |
| Section visits and clicks | **Reports → Engagement → Events**, click an event (for example `section_view`) to see its breakdown |
| Conversions (briefs sent) | **Reports → Engagement → Key events** (after step 5 above) |
| Compare periods | Date picker → **Compare** → "Preceding period" or "Same period last year" |
| Search queries on Google | Google Search Console (already verified), **Performance**. Can be linked to GA4 under **Admin → Product links → Search Console links** |

## Campaign links

To see where a specific post brought visitors, add UTM tags to links you share, for example
`https://pneha1234.github.io/?utm_source=linkedin&utm_medium=social&utm_campaign=january-post`.
They show in **Traffic acquisition** with the dimension "Session campaign".
