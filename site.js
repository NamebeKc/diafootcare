'use strict';

const services = window.SERVICE_CONFIG;
const booking = document.getElementById('booking');
const care = document.getElementById('care-choice');
const reason = document.getElementById('routine-reason');
const reasonLabel = document.getElementById('routine-label');
const careHelp = document.getElementById('care-help');
const calendar = document.getElementById('calendar');
const status = document.getElementById('calendar-status');
const showCalendar = document.getElementById('show-calendar');
const external = document.getElementById('open-calendly');
let scriptReady;
let calendarRequest = 0;
let selectedService;

function updateSummary() {
  const service = services[reason.hidden ? care.value : reason.value || care.value];
  document.getElementById('booking-service').textContent = service.duration ? `${service.label} · ${service.duration}` : service.label;
  document.getElementById('booking-fee').textContent = service.price;
  document.getElementById('booking-deposit').textContent = `£${service.depositAmount} deposit via Stripe`;
  external.href = service.calendlyUrl;
  selectedService = service;
  calendarRequest += 1;
  calendar.replaceChildren();
  calendar.hidden = true;
  status.textContent = '';
  showCalendar.hidden = false;
}

function updateCare() {
  reason.hidden = reasonLabel.hidden = care.value !== 'routine';
  careHelp.hidden = care.value !== 'routine';
  if (reason.hidden) reason.value = '';
  updateSummary();
}

function selectService(key) {
  const target = services[key];
  booking.querySelector(`[name="visit"][value="${target.visit}"]`).checked = true;
  care.replaceChildren();
  for (const [id, service] of Object.entries(services)) {
    if (service.visit === target.visit && !service.routine) {
      care.add(new Option(`${service.label} · ${service.price}`, id));
    }
  }
  care.value = target.routine ? 'routine' : key;
  reason.value = target.routine ? key : '';
  updateCare();
}

function loadCalendly() {
  scriptReady ||= new Promise((resolve, reject) => {
    const script = document.createElement('script');
    script.src = 'https://assets.calendly.com/assets/external/widget.js';
    script.onload = resolve;
    script.onerror = () => {
      script.remove();
      reject(new Error('Calendly unavailable'));
    };
    document.head.append(script);
  }).catch((error) => {
    scriptReady = null;
    throw error;
  });
  return scriptReady;
}

reason.add(new Option('Choose a reason', ''));
for (const [key, service] of Object.entries(services)) {
  if (service.routine) reason.add(new Option(service.label, key));
}

booking.querySelectorAll('[name="visit"]').forEach((control) => {
  control.addEventListener('change', () => selectService(control.value === 'virtual' ? 'virtual' : 'routine'));
});
care.addEventListener('change', updateCare);
reason.addEventListener('change', updateSummary);

document.querySelectorAll('[data-service]').forEach((trigger) => {
  trigger.addEventListener('click', () => {
    selectService(trigger.dataset.service);
    document.getElementById('booking-title').focus({ preventScroll: true });
    showCalendar.click();
  });
});

showCalendar.addEventListener('click', async () => {
  const request = ++calendarRequest;
  const service = selectedService;
  showCalendar.hidden = true;
  calendar.hidden = false;
  status.textContent = 'Loading available dates…';
  try {
    await loadCalendly();
    if (request !== calendarRequest) return;
    window.Calendly.initInlineWidget({
      url: service.calendlyUrl,
      parentElement: calendar,
      // The home event must have its first custom question configured for the visit reason.
      prefill: service.careQuestion ? { customAnswers: { [service.careQuestion]: service.label } } : {},
    });
    status.textContent = '';
  } catch {
    if (request !== calendarRequest) return;
    calendar.hidden = true;
    showCalendar.hidden = false;
    status.textContent = 'The calendar could not load. Use the Calendly link below to continue.';
  }
});

selectService('routine');
booking.hidden = false;
