// Start frontend dev server with correct Node.js path
const { spawn } = require('child_process');

console.log('Starting frontend dev server...');

// Use a simpler approach with shell: true to handle spaces
const devServer = spawn('cmd.exe', ['/c', 'npm', 'run', 'dev'], {
  cwd: __dirname,
  stdio: 'inherit',
  shell: true
});

devServer.on('error', (error) => {
  console.error('Error starting dev server:', error);
});

devServer.on('close', (code) => {
  console.log(`Dev server exited with code ${code}`);
});