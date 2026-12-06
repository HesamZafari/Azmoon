const { defineConfig } = require('@playwright/test');

module.exports = defineConfig({
  testDir: './tests',
  reporter: [['list'], ['html', { open: 'never' }]],
  use: {
    baseURL: process.env.UI_BASE_URL || 'http://localhost:3001',
    browserName: 'chromium',
    trace: 'retain-on-failure',
  },
});
