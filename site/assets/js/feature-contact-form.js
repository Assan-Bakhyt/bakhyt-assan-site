// FR-09 — Contact form validation (Save point).
// Without JS the browser's own `required` checks run and the form opens the mail client
// through action="mailto:". With JS we validate ourselves to show messages in the page
// language, then open a mailto: link with the message pre-filled. Nothing is sent to a server.
(() => {
  const form = document.querySelector('[data-contact-form]');
  if (!form) return;
  form.noValidate = true;

  const fields = [form.elements.name, form.elements.email, form.elements.message];
  const status = form.querySelector('[data-form-status]');
  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const MIN_MESSAGE = 10;

  // Returns the error text for a field, or '' when it is valid.
  const errorFor = (input) => {
    const value = input.value.trim();
    if (!value) return input.dataset.errRequired;
    if (input.type === 'email' && !EMAIL_RE.test(value)) return input.dataset.errFormat;
    if (input.name === 'message' && value.length < MIN_MESSAGE) return input.dataset.errMin;
    return '';
  };

  const check = (input) => {
    const message = errorFor(input);
    const box = document.getElementById(`${input.id}-err`);
    box.textContent = message;            // textContent: input is never inserted as HTML
    box.hidden = !message;
    input.setAttribute('aria-invalid', message ? 'true' : 'false');
    return !message;
  };

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    status.textContent = '';
    const valid = fields.map(check);
    const firstInvalid = fields.find((input, i) => !valid[i]);
    if (firstInvalid) {
      firstInvalid.focus();
      return;
    }
    const [name, email, message] = fields.map((input) => input.value.trim());
    const body = `${message}\n\n— ${name} <${email}>`;
    const url = `mailto:${form.dataset.to}?subject=${encodeURIComponent(form.dataset.subject)}`
      + `&body=${encodeURIComponent(body)}`;
    status.textContent = form.dataset.sent;
    window.location.href = url;
  });

  // After a field was touched, re-check it when the visitor leaves it.
  fields.forEach((input) => input.addEventListener('blur', () => {
    if (input.value) check(input);
  }));
})();
