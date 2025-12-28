const next = require('next');
const http = require('http');
const dev = process.env.NODE_ENV !== 'production';
const app = next({ dev });
const handle = app.getRequestHandler();
const port = 3000;

app.prepare()
  .then(() => {
    console.log('Next.js应用准备就绪，启动开发服务器...');
    
    // 创建HTTP服务器
    const server = http.createServer((req, res) => {
      // 使用Next.js的请求处理器
      handle(req, res);
    });
    
    // 在指定端口上监听
    server.listen(port, (err) => {
      if (err) {
        console.error('启动服务器失败:', err);
        process.exit(1);
      }
      console.log(`> 服务器运行在 http://localhost:${port}`);
    });
  })
  .catch((ex) => {
    console.error('Next.js应用初始化失败:', ex);
    process.exit(1);
  });