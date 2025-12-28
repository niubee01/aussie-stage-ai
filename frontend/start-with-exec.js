const { exec } = require('child_process');
const path = require('path');

// 确保使用正确的工作目录
const cwd = path.resolve(__dirname);

// 打印当前工作目录，以便调试
console.log(`当前工作目录: ${cwd}`);

// 设置环境变量
const env = {
  ...process.env,
  NODE_ENV: 'development',
  PATH: `${process.env.PATH};C:\\Program Files\\nodejs`
};

// 使用exec运行next dev命令
const command = '"C:\\Program Files\\nodejs\\node.exe" ".\\node_modules\\next\\dist\\cli\\next-dev.js"';
console.log(`执行命令: ${command}`);

const child = exec(command, { cwd, env, maxBuffer: 1024 * 1024 * 10 }, (error, stdout, stderr) => {
  console.log('stdout:', stdout);
  console.log('stderr:', stderr);
  if (error) {
    console.error('执行错误:', error);
  }
});

// 实时输出
child.stdout.on('data', (data) => {
  console.log('stdout:', data);
});

child.stderr.on('data', (data) => {
  console.error('stderr:', data);
});

child.on('close', (code) => {
  console.log(`子进程退出，退出码: ${code}`);
});

child.on('error', (error) => {
  console.error('子进程错误:', error);
});