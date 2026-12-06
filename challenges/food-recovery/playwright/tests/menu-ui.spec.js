const { test, expect } = require('@playwright/test');

const cases = [
  { title: 'empty menu', response: { json: { menu: [] } }, indicator: 'menu-empty' },
  { title: 'unavailable menu', response: { status: 503, json: { message: 'Unavailable' } }, indicator: 'menu-error' },
];

for (const scenario of cases) {
  test(`shows feedback for an ${scenario.title}`, async ({ page }) => {
    // Install the route before navigation to catch the initial GET.
    await page.route('**/menu', async (route) => {
      if (route.request().method() !== 'GET') return route.fallback();
      await route.fulfill(scenario.response);
    });
    await page.goto('/');
    await expect(page.getByTestId(scenario.indicator)).toBeVisible();
    await expect(page.getByTestId('menu-item')).toHaveCount(0);
  });
}
