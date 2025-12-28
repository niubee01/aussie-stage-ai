// Next.js 配置文件
/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  images: {
    domains: ['localhost'],
  },
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: 'http://localhost:8000/api/:path*',
      },
      {
        source: '/health/:path*',
        destination: 'http://localhost:8000/health/:path*',
      },
    ]
  },
}

module.exports = nextConfig