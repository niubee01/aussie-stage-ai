// Start frontend dev server directly using local next installation
const { spawn } = require('child_process');
const path = require('path');

console.log('Starting frontend dev server...');

// Get the path to the local next executable
const nextPath = path.join(__dirname, 'node_modules', '.bin', 'next');

// Run next dev directly
const devServer = spawn('C:\\Program Files\\nodejs\\node.exe', [nextPath, 'dev'], {
  cwd: __dirname,
  stdio: 'inherit'
});

devServer.on('error', (error) => {
  console.error('Error starting dev server:', error);
});

devServer.on('close', (code) => {
  console.log(`Dev server exited with code ${code}`);
});