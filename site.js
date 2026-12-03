'use strict';
const config = window.diaFootCare;
const link = (id, value) => {
  if (!value) return false;
  let url;
  try { url = new URL(value); } catch { return false; }
  if (url.protocol !== 'https:' || url.username || url.password) return false;
  const anchor = document.getElementById(id);
  anchor.href = url.href;
  anchor.hidden = false;
  return true;
};

const booking = document.getElementById('booking');
const bookingStatus = document.getElementById('booking-status');
const stripe = link('stripe', config.stripeUrl);
const paystack = link('paystack', config.paystackUrl);
if (stripe || paystack) {
  document.getElementById('payment-copy').textContent = 'Use the checkout link for the currency on your booking confirmation.';
}
if (/^[1-9][0-9]{7,14}$/.test(config.whatsappNumber)) {
  const message = encodeURIComponent('Hello DiaFootCare, I’d like to speak with a consultant.');
  link('whatsapp', 'https://wa.me/' + config.whatsappNumber + '?text=' + message);
}

booking.addEventListener('submit', (event) => {
  event.preventDefault();
  const services = new FormData(booking).getAll('service');
  if (!services.length) {
    bookingStatus.textContent = 'Choose at least one service.';
    booking.querySelector('[name="service"]').focus();
    return;
  }

  const virtual = services.includes('virtual');
  if (virtual && services.length > 1) {
    bookingStatus.textContent = 'Book home visits and virtual consultations separately. Uncheck one appointment type to continue.';
    return;
  }

  const schedulingUrl = virtual ? config.virtualVisitUrl : config.homeVisitUrl;
  if (!schedulingUrl) {
    bookingStatus.textContent = 'Online scheduling is unavailable for this appointment. Please email DiaFootCare for help.';
    return;
  }
  window.location.assign(schedulingUrl);
});
booking.querySelector('button[type="submit"]').disabled = false;
