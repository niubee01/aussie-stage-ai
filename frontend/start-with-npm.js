const { spawn } = require('child_process');
const path = require('path');

// 确保使用正确的工作目录
const cwd = path.resolve(__dirname);

// 打印当前工作目录，以便调试
console.log(`当前工作目录: ${cwd}`);

// 使用完整的npm路径
const npmPath = path.join('C:\\', 'Program Files', 'nodejs', 'node_modules', 'npm', 'bin', 'npm-cli.js');
const nodePath = path.join('C:\\', 'Program Files', 'nodejs', 'node.exe');

console.log(`Node.js 路径: ${nodePath}`);
console.log(`npm 路径: ${npmPath}`);

// 启动npm run dev
const npmProcess = spawn(nodePath, [npmPath, 'run', 'dev'], {
  cwd,
  stdio: 'inherit',
  env: {
    ...process.env,
    PATH: `${process.env.PATH};C:\\Program Files\\nodejs`
  }
});

// 处理错误
npmProcess.on('error', (err) => {
  console.error('启动npm失败:', err);
  process.exit(1);
});

// 处理退出
npmProcess.on('exit', (code) => {
  console.log(`npm进程退出，退出码: ${code}`);
  process.exit(code);
});