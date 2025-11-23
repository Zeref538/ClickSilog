// Learn more https://docs.expo.dev/guides/customizing-metro
const { getDefaultConfig } = require('expo/metro-config');
const path = require('path');

/** @type {import('expo/metro-config').MetroConfig} */
// Use __dirname for local development, process.cwd() for EAS builds
const projectRoot = __dirname || process.cwd();
const config = getDefaultConfig(projectRoot);

// Exclude problematic directories from file watching
config.watchFolders = [projectRoot];

// Block list for directories Metro should ignore
config.resolver = {
  ...config.resolver,
  blockList: [
    // Ignore native build directories (not the working directory)
    /android\/build\/.*/,
    /ios\/build\/.*/,
    /.*\/node_modules\/@react-native\/gradle-plugin\/.*\/build\/.*/,
    /.*\/\.gradle\/.*/,
    /.*\/\.cxx\/.*/,
    // Ignore corrupted or inaccessible paths (Windows-specific)
    /C:\\1\\/,
    /.*\\utils\\$/,
  ],
  sourceExts: [...(config.resolver?.sourceExts || []), 'jsx', 'js', 'ts', 'tsx', 'json'],
};

module.exports = config;

