const path = require('node:path');

// The stock 2.4.1 bundle embeds Three r97. Build its ES class models with
// r112 instead, matching the renderer in the ipyvolume WebXR branch.
module.exports = {
    entry: require.resolve('jupyter-threejs/src/index.js'),
    output: {
        path: path.resolve(__dirname, 'js'),
        filename: 'jupyter-threejs-xr.js',
        library: { name: 'jupyter-threejs', type: 'amd' },
    },
    resolve: { extensions: ['.autogen.js', '.js', '.json'] },
    externals: {
        '@jupyter-widgets/base': '@jupyter-widgets/base',
        '@jupyter-widgets/base/lib/utils': '@jupyter-widgets/base',
    },
};
