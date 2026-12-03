'use strict';
const config = window.diaFootCare;
const booking = document.getElementById('booking');
const bookingStatus = document.getElementById('booking-status');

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
