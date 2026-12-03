# DiaFootCare

Public website for [diafootcare.com](https://diafootcare.com), prepared for Hostinger.

## Local preview

Run `python -m http.server 8000` from the repository root and open `http://localhost:8000`.

## Booking and checkout

Set the public home-visit and virtual appointment URLs in `clinic-config.js`.
Calendly collects the appointment deposit and sends the booking confirmation.
The existing-booking Stripe payment link is in `index.html`.

See [Hostinger installation instructions](HOSTINGER.txt) for staging and launch checks.

## Calendly event setup

Each entry in `SERVICE_CONFIG` can override its `calendlyUrl` once a dedicated
paid event exists. Home services currently use the shared Medway event.
After adding a custom short-answer question for the selected care, set
`careQuestion` to its answer key (for example, `'a1'` for the first custom
question). Confirm its position in Calendly first so the selection does not
fill an unrelated question. The inline widget uses that setting for prefill.

## Foot care blog

See the [blog editorial guide](editorial/README.md) for the keyword research,
staff email submissions and publishing instructions.
