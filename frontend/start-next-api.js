const next = require('next');
const dev = process.env.NODE_ENV !== 'production';
const app = next({ dev });
const handle = app.getRequestHandler();

app.prepare()
  .then(() => {
    console.log('Next.js应用准备就绪，启动开发服务器...');
    // 这里我们不创建HTTP服务器，因为next-dev.js已经会处理这个
    // 我们只是确保next应用能够正确初始化
    console.log('Next.js应用初始化成功！');
  })
  .catch((ex) => {
    console.error('Next.js应用初始化失败:', ex);
    process.exit(1);
  });