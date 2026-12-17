const policy = document.getElementById('deposit-policy-agreement');
const checkout = document.getElementById('deposit-checkout');

function updateCheckout() {
  checkout.disabled = !policy.checked;
}

policy.addEventListener('change', updateCheckout);
window.addEventListener('pageshow', updateCheckout);
checkout.addEventListener('click', () => {
  if (!policy.checked) return;
  window.open(checkout.dataset.checkoutUrl, '_blank', 'noopener,noreferrer');
});
updateCheckout();
