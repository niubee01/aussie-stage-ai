const { spawn } = require('child_process');
const path = require('path');

// 使用完整的 node.exe 路径
const nodePath = 'C:\\Program Files\\nodejs\\node.exe';

// 确保使用正确的工作目录
const cwd = path.resolve(__dirname);

// 打印当前工作目录和Node.js路径，以便调试
console.log(`当前工作目录: ${cwd}`);
console.log(`Node.js 路径: ${nodePath}`);

// Next.js CLI的路径
const nextPath = path.join(cwd, 'node_modules', 'next', 'dist', 'cli', 'next.js');

// 启动Next.js开发服务器
const nextProcess = spawn(nodePath, [nextPath, 'dev'], {
  cwd,
  stdio: 'inherit',
  env: {
    ...process.env,
    NODE_ENV: 'development',
    PATH: `${process.env.PATH};C:\\Program Files\\nodejs`
  }
});

// 处理错误
nextProcess.on('error', (err) => {
  console.error('启动Next.js开发服务器失败:', err);
  process.exit(1);
});

// 处理退出
nextProcess.on('exit', (code) => {
  console.log(`Next.js开发服务器退出，退出码: ${code}`);
  process.exit(code);
});