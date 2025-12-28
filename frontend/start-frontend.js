const { spawn } = require('child_process');
const path = require('path');

// 使用完整的 node.exe 路径
const nodePath = 'C:\\Program Files\\nodejs\\node.exe';

// Next.js 开发服务器的路径
const nextDevPath = path.join(__dirname, 'node_modules', 'next', 'dist', 'cli', 'next-dev.js');

// 启动 Next.js 开发服务器
const nextProcess = spawn(nodePath, [nextDevPath], {
  cwd: __dirname,
  stdio: 'inherit',
  env: {
    ...process.env,
    NODE_ENV: 'development'
  }
});

// 处理错误
nextProcess.on('error', (err) => {
  console.error('启动 Next.js 开发服务器失败:', err);
  process.exit(1);
});

// 处理退出
nextProcess.on('exit', (code) => {
  console.log(`Next.js 开发服务器退出，退出码: ${code}`);
  process.exit(code);
});