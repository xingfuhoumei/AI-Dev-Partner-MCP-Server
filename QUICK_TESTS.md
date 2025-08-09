# AI开发伙伴MCP - 快速对话测试

## 🚀 5分钟快速测试

直接复制以下对话到你的AI Agent聊天框：

### 1. 代码质量分析
```
分析这段Python代码的质量：

def calculate_score(data):
    total = 0
    for item in data:
        if item > 0:
            if item < 100:
                total += item
    return total / len(data) if data else 0
```

### 2. 智能重构建议
```
这个函数嵌套太深，给我重构建议：

def process_user_input(user_data):
    if user_data:
        if 'name' in user_data:
            if len(user_data['name']) > 0:
                if user_data['name'].isalpha():
                    return user_data['name'].title()
    return None
```

### 3. 团队协作会话
```
为我们团队创建一个代码协作会话，参与者：张开发、李测试、王产品
```

### 4. 智能模板生成
```
生成一个Python数据处理类的模板，类名叫DataAnalyzer
```

### 5. 项目健康评估
```
分析当前项目的整体健康状况和改进建议
```

## 📊 模板生成专项测试

### API模板
```
生成一个用户管理的FastAPI应用模板
```

### 测试模板
```
为DataProcessor类生成单元测试模板
```

### 配置模板
```
创建一个完整的Python应用配置文件模板
```

### Docker模板
```
为我的Python应用生成Dockerfile
```

## 🔧 协作功能测试

### 文件分享
```
将main.py文件分享到会话abc123中，分享者是张开发
```

### 变更同步
```
同步协作会话abc123的最新变更
```

## ❌ 错误处理测试

### 文件不存在
```
分析文件"不存在的文件.py"的代码质量
```

### 无效模板类型
```
生成一个"无效类型"的模板
```

### 不存在的会话
```
在会话"不存在123"中分享文件test.py
```

---

## ✅ 期待的AI响应模式

每个测试都应该看到AI：
1. **识别需求** - 理解用户请求
2. **调用工具** - 使用正确的MCP工具
3. **解析结果** - 处理工具返回的数据
4. **友好回复** - 用自然语言展示结果

## 📋 测试检查清单

- [ ] AI正确识别了功能需求
- [ ] 调用了正确的MCP工具
- [ ] 工具参数设置合理
- [ ] 返回结果格式正确
- [ ] 错误处理得当
- [ ] 响应时间合理（<3秒）

**开始测试吧！** 🎯