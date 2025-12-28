with open('app/modules/ai/api_client.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# 保留前550行，删除错误添加的代码
with open('api_client_fixed.py', 'w', encoding='utf-8') as f:
    f.writelines(lines[:550])

print(f"Fixed file created with {len(lines[:550])} lines")