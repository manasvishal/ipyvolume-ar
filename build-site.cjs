const { copyFileSync, mkdirSync, readdirSync } = require('node:fs');
const { dirname, join } = require('node:path');

function publish(source, destination = source) {
  const target = join('dist', destination);
  mkdirSync(dirname(target), { recursive: true });
  copyFileSync(source, target);
}

publish('ar_scatter_test.html', 'index.html');
for (const page of ['ar_test.html', 'ar_scatter_test.html']) publish(page);
for (const asset of ['require.min.v2.3.4.js', 'embed-amd_v0.20.1.js', 'ipyvolume_v0.6.0-alpha.10.js', 'jupyter-threejs-xr.js', 'jupyter-threejs-xr.LICENSE', 'jupyter-threejs-xr.js.LICENSE.txt', 'jupyter-vue.js', 'jupyter-vuetify.js', 'bqplot.js']) publish(`js/${asset}`);
const icons = 'js/font-awesome-4.7.0';
publish(`${icons}/css/font-awesome.min.css`);
for (const font of readdirSync(`${icons}/fonts`)) {
  if (/^fontawesome-webfont\.(woff2?|ttf|svg|eot)$/.test(font)) publish(`${icons}/fonts/${font}`);
}
