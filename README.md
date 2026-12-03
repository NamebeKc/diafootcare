# DiaFootCare

Public website for [diafootcare.com](https://diafootcare.com), prepared for Hostinger.

## Local preview

Run `python -m http.server 8000` from the repository root and open `http://localhost:8000`.

## Booking and checkout

Set the public home-visit and virtual appointment URLs in `clinic-config.js`.
Calendly collects the appointment deposit and sends the booking confirmation.
The existing-booking Stripe payment link is in `index.html`.

See [Hostinger installation instructions](HOSTINGER.txt) for staging and launch checks.
