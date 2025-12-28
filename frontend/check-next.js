const path = require('path');

// 打印当前工作目录
console.log('当前工作目录:', process.cwd());

// 尝试加载next包
try {
  const next = require('next');
  console.log('成功加载next包');
  console.log('next包版本:', next.version || '未知');
} catch (error) {
  console.error('加载next包失败:', error);
}

// 检查next-dev.js文件是否存在
const nextDevPath = path.join(__dirname, 'node_modules', 'next', 'dist', 'cli', 'next-dev.js');
const fs = require('fs');
if (fs.existsSync(nextDevPath)) {
  console.log('next-dev.js文件存在:', nextDevPath);
  // 读取文件前几行以确认内容
  const content = fs.readFileSync(nextDevPath, 'utf8');
  console.log('next-dev.js文件前500字符:', content.substring(0, 500));
} else {
  console.error('next-dev.js文件不存在:', nextDevPath);
}