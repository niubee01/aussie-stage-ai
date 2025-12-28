'use client';

// 主页面组件
import React, { useState, useRef, useEffect } from 'react';
// 暂时注释掉 react-compare-image 的导入，使用自定义的图片对比组件
// import ReactCompareImage from 'react-compare-image';

// 风格映射（与后端保持一致）
const STYLE_MAPPING = {
  'clayton_student': 'Clayton Student (极简 IKEA 风格)',
  'modern_apartment': 'Modern Apartment (现代公寓风格)',
  'coastal_vibe': 'Coastal Vibe (海滨风格)',
  'industrial_loft': 'Industrial Loft (工业阁楼风格)',
  'hamptons_style': 'Hamptons Style (汉普顿风格)',
  'scandinavian': 'Scandinavian (北欧风格)',
  'mid_century_modern': 'Mid-Century Modern (中世纪现代风格)',
  'bohemian': 'Bohemian (波西米亚风格)'
};

// 房间类型映射
const ROOM_TYPE_MAPPING = {
  'Living Room': 'Living Room (客厅)',
  'Bedroom': 'Bedroom (卧室)',
  'Kitchen': 'Kitchen (厨房)',
  'Bathroom': 'Bathroom (浴室)',
  'Dining Room': 'Dining Room (餐厅)',
  'Empty Room': 'Empty Room (空房间)'
};

// 自定义图片对比组件
const ImageCompare = ({
  leftImage,
  rightImage,
  leftLabel,
  rightLabel
}: {
  leftImage: string;
  rightImage: string;
  leftLabel: string;
  rightLabel: string;
}) => {
  const [position, setPosition] = useState<number>(50);
  const containerRef = useRef<HTMLDivElement>(null);

  const handleMouseMove = (e: React.MouseEvent<HTMLDivElement>) => {
    if (!containerRef.current) return;
    
    const rect = containerRef.current.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const percentage = (x / rect.width) * 100;
    setPosition(percentage);
  };

  return (
    <div 
      ref={containerRef}
      className="relative w-full h-full cursor-ew-resize overflow-hidden"
      onMouseMove={handleMouseMove}
    >
      {/* 生成图（右侧）- 应该在底层 */}
      <div className="absolute inset-0 z-10">
        <img 
          src={rightImage} 
          alt={rightLabel} 
          className="w-full h-full object-cover"
          key={rightImage}  // 添加 key 属性确保图片变化时重新渲染
        />
        <div className="absolute bottom-4 right-4 bg-black bg-opacity-50 text-white px-2 py-1 rounded text-sm">
          {rightLabel}
        </div>
      </div>
      
      {/* 原图（左侧）- 应该在顶层，通过遮罩显示 */}
      <div 
        className="absolute inset-0 overflow-hidden z-20"
        style={{ 
          width: `${100 - position}%`,
          borderRight: '2px solid white'
        }}
      >
        <img 
          src={leftImage} 
          alt={leftLabel} 
          className="w-full h-full object-cover"
          key={leftImage}  // 添加 key 属性确保图片变化时重新渲染
        />
        <div className="absolute bottom-4 left-4 bg-black bg-opacity-50 text-white px-2 py-1 rounded text-sm">
          {leftLabel}
        </div>
      </div>
      
      {/* 分隔线手柄 */}
      <div 
        className="absolute top-0 bottom-0 w-4 bg-white bg-opacity-50 flex items-center justify-center cursor-col-resize z-30"
        style={{ left: `calc(${position}% - 10px)` }}
      >
        <div className="w-6 h-6 bg-white rounded-full flex items-center justify-center">
          <div className="w-1 h-3 bg-gray-500"></div>
        </div>
      </div>
    </div>
  );
};

export default function Home() {
  const [image, setImage] = useState<File | null>(null);
  const [style, setStyle] = useState<string>('modern_apartment');
  const [roomType, setRoomType] = useState<string>('Living Room');
  const [loading, setLoading] = useState<boolean>(false);
  const [result, setResult] = useState<{ before: string; after: string } | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [cooldown, setCooldown] = useState<number>(0);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const cooldownRef = useRef<NodeJS.Timeout | null>(null);
  const lastRequestTimeRef = useRef<number>(0);

  // 清理cooldown定时器
  useEffect(() => {
    return () => {
      if (cooldownRef.current) {
        clearInterval(cooldownRef.current);
      }
    };
  }, []);

  // 处理cooldown倒计时
  useEffect(() => {
    if (cooldown > 0) {
      cooldownRef.current = setInterval(() => {
        setCooldown((prev) => {
          if (prev <= 1) {
            if (cooldownRef.current) {
              clearInterval(cooldownRef.current);
            }
            return 0;
          }
          return prev - 1;
        });
      }, 1000);
    }
  }, [cooldown]);

  // 处理文件上传
  const handleFileUpload = (files: FileList | null) => {
    if (files && files[0]) {
      const selectedFile = files[0];
      if (selectedFile.type.startsWith('image/')) {
        setImage(selectedFile);
        setError(null);
      } else {
        setError('请上传图片文件');
      }
    }
  };

  // 处理拖放事件
  const handleDragOver = (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    e.currentTarget.classList.add('active');
  };

  const handleDragLeave = (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    e.currentTarget.classList.remove('active');
  };

  const handleDrop = (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    e.currentTarget.classList.remove('active');
    handleFileUpload(e.dataTransfer.files);
  };

  // 处理点击上传
  const handleClickUpload = () => {
    fileInputRef.current?.click();
  };

  // 处理生成按钮点击
  const handleGenerate = async () => {
    if (!image) {
      setError('请先上传图片');
      return;
    }

    // 检查是否在cooldown期间
    if (cooldown > 0) {
      setError(`请等待 ${cooldown} 秒后再试`);
      return;
    }

    // 检查请求频率（限制每10秒最多1次请求）
    const now = Date.now();
    const timeSinceLastRequest = now - lastRequestTimeRef.current;
    if (timeSinceLastRequest < 10000) {
      const waitTime = Math.ceil((10000 - timeSinceLastRequest) / 1000);
      setError(`请求过于频繁，请等待 ${waitTime} 秒后再试`);
      return;
    }

    setLoading(true);
    setError(null);
    lastRequestTimeRef.current = now;

    try {
      const formData = new FormData();
      formData.append('file', image);
      formData.append('style', style);
      formData.append('room_type', roomType);

      console.log('开始发送请求到:', '/api/v1/stage_image');
      console.log('上传的图片信息:', image);
      console.log('选择的风格:', style);
      console.log('选择的房间类型:', roomType);

      const response = await fetch('/api/v1/stage_image', {
        method: 'POST',
        body: formData,
      });

      console.log('收到响应:', response);

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        const errorMessage = errorData.detail || response.statusText;
        
        // 处理Replicate API限流和余额不足的情况
        if (errorMessage.includes('Request was throttled') || errorMessage.includes('rate limit')) {
          // 设置10秒cooldown
          setCooldown(10);
          throw new Error('API请求频率过高，请稍后再试。系统限制为每分钟6次请求。');
        } else if (errorMessage.includes('credit') || errorMessage.includes('余额')) {
          throw new Error('API账户余额不足，请联系管理员充值。');
        } else {
          throw new Error(`服务器响应错误: ${response.status} - ${errorMessage}`);
        }
      }

      const data = await response.json();
      console.log('响应数据:', data);

      if (data.image_url) {
        // 创建本地预览 URL
        const beforeUrl = URL.createObjectURL(image);
        
        // 检查返回的图片URL是否为数组，如果是则取第一个元素
        const imageUrl = Array.isArray(data.image_url) ? data.image_url[0] : data.image_url;
        
        setResult({
          before: beforeUrl,
          after: imageUrl
        });
      } else if (data.data && data.data.image_url) {
        // 处理 virtual_staging 端点的响应格式
        const beforeUrl = URL.createObjectURL(image);
        const imageUrl = Array.isArray(data.data.image_url) ? data.data.image_url[0] : data.data.image_url;
        
        setResult({
          before: beforeUrl,
          after: imageUrl
        });
      } else {
        throw new Error('生成图片失败: 没有返回图片URL');
      }
    } catch (err) {
      console.error('生成失败:', err);
      setError(`生成失败: ${err instanceof Error ? err.message : '未知错误'}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-blue-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-3xl font-bold text-center text-gray-900 mb-8">
          AussieStage AI - 虚拟软装生成
        </h1>

        {/* 上传区域 */}
        <div 
          className="upload-area mb-6 border-2 border-dashed border-gray-300 rounded-lg p-8 text-center transition-all duration-300 hover:border-blue-500 hover:bg-blue-50 cursor-pointer"
          onDragOver={handleDragOver}
          onDragLeave={handleDragLeave}
          onDrop={handleDrop}
          onClick={handleClickUpload}
        >
          <input
            type="file"
            ref={fileInputRef}
            onChange={(e) => handleFileUpload(e.target.files)}
            className="hidden"
            accept="image/*"
          />
          {image ? (
            <div className="flex flex-col items-center">
              <img 
                src={URL.createObjectURL(image)} 
                alt="预览" 
                className="max-h-48 object-contain mb-4 rounded"
              />
              <p className="text-sm text-gray-600">{image.name}</p>
            </div>
          ) : (
            <div className="flex flex-col items-center">
              <svg
                xmlns="http://www.w3.org/2000/svg"
                className="h-16 w-16 text-gray-400 mb-4"
                fill="none"
                viewBox="0 0 24 24"
                stroke="currentColor"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"
                />
              </svg>
              <p className="text-gray-600 mb-2">拖放图片到此处，或点击上传</p>
              <p className="text-sm text-gray-500">支持 JPG、PNG 等图片格式</p>
            </div>
          )}
        </div>

        {/* 房间类型选择 */}
        <div className="mb-6">
          <label htmlFor="roomType" className="block text-sm font-medium text-gray-700 mb-2">
            房间类型
          </label>
          <select
            id="roomType"
            value={roomType}
            onChange={(e) => setRoomType(e.target.value)}
            className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          >
            {Object.entries(ROOM_TYPE_MAPPING).map(([key, value]) => (
              <option key={key} value={key}>
                {value}
              </option>
            ))}
          </select>
        </div>

        {/* 风格选择 */}
        <div className="mb-6">
          <label htmlFor="style" className="block text-sm font-medium text-gray-700 mb-2">
            选择风格
          </label>
          <select
            id="style"
            value={style}
            onChange={(e) => setStyle(e.target.value)}
            className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          >
            {Object.entries(STYLE_MAPPING).map(([key, value]) => (
              <option key={key} value={key}>
                {value}
              </option>
            ))}
          </select>
        </div>

        {/* 错误提示 */}
        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-6 animate-fade-in">
            <div className="flex items-center">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-.333-1.732-.333-2.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
              </svg>
              <span>{error}</span>
            </div>
          </div>
        )}

        {/* 生成按钮 */}
        <button
          onClick={handleGenerate}
          disabled={loading || !image || cooldown > 0}
          className="w-full mb-8 bg-blue-500 text-white px-6 py-3 rounded-lg font-medium transition-all duration-300 hover:bg-blue-600 hover:shadow-lg disabled:bg-gray-300 disabled:cursor-not-allowed"
        >
          {loading ? (
            <div className="flex items-center justify-center">
              <div className="animate-spin rounded-full h-8 w-8 border-t-2 border-b-2 border-white mr-2"></div>
              生成中...
            </div>
          ) : cooldown > 0 ? (
            <div className="flex items-center justify-center">
              <div className="animate-pulse mr-2">⏱️</div>
              冷却中... {cooldown}秒
            </div>
          ) : (
            '生成虚拟软装'
          )}
        </button>

        {/* 结果展示 */}
        {result ? (
          <div className="mt-8 rounded-lg overflow-hidden shadow-lg animate-fade-in">
            <h2 className="text-xl font-semibold text-center text-gray-800 mb-4">
              {result.after ? '对比效果' : '原图预览'}
            </h2>
            <div className="relative h-96">
              {/* 严格检查生成的图片是否存在，只有当result.after有值时才渲染对比组件 */}
              {result.after && result.after.trim() !== '' ? (
                <ImageCompare
                  leftImage={result.before}
                  rightImage={result.after}
                  leftLabel="原图"
                  rightLabel="虚拟软装后"
                />
              ) : (
                /* 生成的图片不存在时，只显示原图 */
                <img 
                  src={result.before} 
                  alt="原图" 
                  className="w-full h-full object-contain"
                />
              )}
            </div>
            {/* 下载按钮 - 只有当生成了新图时才显示 */}
            {result.after && result.after.trim() !== '' && (
              <div className="flex justify-center mt-4 mb-6">
                <button
                  onClick={() => {
                    const link = document.createElement('a');
                    link.href = result.after;
                    link.download = 'virtual-staging-result.jpg';
                    document.body.appendChild(link);
                    link.click();
                    document.body.removeChild(link);
                  }}
                  className="bg-green-500 text-white px-4 py-2 rounded-lg font-medium hover:bg-green-600 transition-colors"
                >
                  下载生成结果
                </button>
              </div>
            )}
          </div>
        ) : loading ? (
          /* 加载状态提示 */
          <div className="mt-8 rounded-lg overflow-hidden shadow-lg animate-fade-in p-8 bg-white">
            <div className="flex flex-col items-center justify-center">
              <div className="animate-spin rounded-full h-16 w-16 border-t-4 border-b-4 border-blue-500 mb-4"></div>
              <h2 className="text-xl font-semibold text-center text-gray-800 mb-2">生成中...</h2>
              <p className="text-gray-600 text-center">正在为您生成虚拟软装效果，请耐心等待</p>
            </div>
          </div>
        ) : null}

        {/* 使用提示 */}
        <div className="mt-8 bg-yellow-50 border border-yellow-200 text-yellow-800 px-4 py-3 rounded-lg">
          <h3 className="font-semibold mb-2">使用提示</h3>
          <ul className="list-disc list-inside text-sm space-y-1">
            <li>系统限制为每分钟最多6次请求，请合理安排使用</li>
            <li>上传的图片建议为清晰的空房间照片，以获得最佳效果</li>
            <li>生成过程可能需要几秒钟时间，请耐心等待</li>
            <li>如果遇到"余额不足"错误，请联系管理员充值</li>
          </ul>
        </div>
      </div>
    </div>
  );
}