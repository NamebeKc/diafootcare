// These are the confirmed paid events. Override individual calendlyUrl values
// below when the clinic publishes dedicated Stripe-enabled specialist events.
const homeVisitUrl = 'https://calendly.com/arthur-okoye-diafootcare/30min';
const virtualVisitUrl = 'https://calendly.com/arthur-okoye-diafootcare/virtual-podiatry-consultation';
const homeService = { visit: 'home', calendlyUrl: homeVisitUrl, price: '£65', depositAmount: 20, duration: '30-minute booking slot', careQuestion: 'a1' };

window.SERVICE_CONFIG = {
  routine: { ...homeService, label: 'Routine home visit' },
  initial: { ...homeService, label: 'Initial podiatry assessment', routine: true },
  diabetic: { ...homeService, label: 'Diabetic foot assessment', routine: true },
  'high-risk': { ...homeService, label: 'High-risk foot care follow-up', routine: true },
  nail: { ...homeService, label: 'Nail care', routine: true },
  corn: { ...homeService, label: 'Corn and callus care', routine: true },
  fungal: { ...homeService, label: 'Fungal skin and nail treatment', routine: true },
  review: { ...homeService, label: 'Short review', routine: true },
  msk: { ...homeService, label: 'MSK / biomechanical assessment', price: '£110' },
  'msk-follow': { ...homeService, label: 'MSK follow-up', price: '£65' },
  orthotics: { ...homeService, label: 'Custom orthotics', price: 'From £410' },
  bundle: { ...homeService, label: 'MSK assessment and custom orthotics bundle', price: 'From £495' },
  insoles: { ...homeService, label: 'Simple insoles', price: 'From £69' },
  surgery: { ...homeService, label: 'Ingrown toenail surgery package', price: '£495' },
  verruca: { ...homeService, label: 'Verruca treatment', price: 'From £60 · Age 65+ from £57' },
  prescription: { ...homeService, label: 'Visit to discuss a private prescription', price: 'Visit fee + £25 if clinically indicated · Age 65+ add-on £23.75' },
  wound: { ...homeService, label: 'Foot wound management', price: 'Price after assessment' },
  virtual: { visit: 'virtual', calendlyUrl: virtualVisitUrl, label: 'Virtual podiatry consultation', price: '£30', depositAmount: 20, duration: null },
};
