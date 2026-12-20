const { abrir } = require('./abrir');
(async () => {
  const { browser, page, ir } = await abrir();
  await ir('/agenda/dashboard');
  await page.waitForTimeout(2000);
  await page.locator('select').filter({ hasText: 'Janeiro' }).first().selectOption({ label: 'Janeiro' });
  await page.locator('input[type=number]').first().fill('2027');
  await page.getByRole('button', { name: /Buscar/ }).click();
  await page.waitForTimeout(4000);
  await page.locator('.card', { hasText: 'Particular x' }).last().screenshot({ path: __dirname + '/screenshots/12-dashboard.png' });
  await browser.close();
})().catch(e => { console.error(e.message.slice(0, 500)); process.exit(1); });
