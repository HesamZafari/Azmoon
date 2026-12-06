const { test, expect } = require('@playwright/test');

async function createOrder(page) {
  await page.goto('/');
  const dish = page.getByTestId('menu-item').first();
  await expect(dish).toBeVisible();
  await dish.getByTestId('add-item').click();
  await page.getByTestId('submit-order').click();
  await expect(page.getByTestId('order-status')).toHaveText('pending');
}

test('checkout shows a paid order', async ({ page }) => {
  await createOrder(page);
  await page.getByTestId('pay-order').click();
  await expect(page.getByTestId('order-status')).toHaveText('paid');
});

test('the customer can retry payment after a temporary error', async ({ page }) => {
  await createOrder(page);
  const paymentUrl = /\/order\/[^/]+\/pay$/;
  const failPayment = async (route) => {
    if (route.request().method() !== 'POST') return route.fallback();
    await route.fulfill({ status: 503, json: { message: 'Temporary payment failure' } });
  };
  // Intercept the POST only. Status reads still reach the local API.
  await page.route(paymentUrl, failPayment);
  await page.getByTestId('pay-order').click();
  await expect(page.getByTestId('payment-error')).toBeVisible();
  await expect(page.getByTestId('order-status')).toHaveText('pending');

  // Let the next click reach the backend.
  await page.unroute(paymentUrl, failPayment);
  await page.getByTestId('pay-order').click();
  await expect(page.getByTestId('order-status')).toHaveText('paid');
  await expect(page.getByTestId('payment-error')).toBeHidden();
});
