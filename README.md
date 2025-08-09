# AI Dev Partner MCP Server

🤖 **智能开发伙伴** - AI驱动的开发辅助MCP服务器

## 🌟 核心特性

### 🔍 AI代码分析
- **质量评估**: 智能代码质量评分和复杂度分析
- **问题检测**: 自动发现代码中的潜在问题
- **改进建议**: 基于最佳实践的智能优化建议

### 🔧 重构助手
- **复杂度分析**: 识别高复杂度函数和方法
- **重复检测**: 发现重复代码并提供重构建议
- **命名规范**: 检查并建议改进命名约定
- **结构优化**: 分析代码结构并提供优化方案

### 👥 协作开发
- **会话管理**: 创建和管理团队协作会话
- **文件共享**: 实时文件共享和同步
- **变更追踪**: 详细的变更历史记录
- **冲突检测**: 智能检测和解决协作冲突

### 🏥 项目健康监控
- **多维度评估**: 代码质量、测试覆盖率、依赖健康度等
- **趋势分析**: 项目健康度历史趋势跟踪
- **智能预警**: 基于阈值的自动预警系统
- **改进路线**: 个性化的项目改进建议

### 🤖 智能模板
- **代码生成**: 支持多种编程语言的代码模板
- **最佳实践**: 集成行业最佳实践的模板
- **自定义选项**: 灵活的模板定制功能
- **文档生成**: 自动生成配套文档

### 📚 文档智能化
- **自动生成**: 基于代码结构自动生成文档
- **覆盖率分析**: 文档覆盖率统计和分析
- **README建议**: 智能生成README文件内容

## 🚀 快速开始

### 安装依赖
```bash
pip install mcp requests pydantic
```

### 运行服务器
```bash
python server.py
```

### 基本使用
```python
from mcp.client import Client

# 创建客户端连接
client = Client("http://localhost:8000")

# 分析代码质量
result = client.call_tool("analyze_code_quality", {
    "file_path": "my_code.py",
    "language": "python"
})

# 生成重构建议
result = client.call_tool("suggest_refactoring", {
    "file_path": "my_code.py",
    "focus_area": "functions"
})

# 评估项目健康度
result = client.call_tool("analyze_project_health", {
    "project_path": "/path/to/project"
})
```

## 🛠️ 工具列表

| 工具名称 | 功能描述 | 主要参数 |
|---------|----------|----------|
| `analyze_code_quality` | AI代码质量分析 | `file_path`, `language` |
| `suggest_refactoring` | 智能重构建议 | `file_path`, `focus_area` |
| `generate_code_documentation` | 智能文档生成 | `file_path`, `doc_style` |
| `create_collaboration_session` | 创建协作会话 | `session_name`, `participants` |
| `share_file_in_session` | 会话文件共享 | `session_id`, `file_path`, `participant` |
| `sync_collaboration_changes` | 同步协作变更 | `session_id`, `since_timestamp` |
| `analyze_project_health` | 项目健康度分析 | `project_path`, `include_history` |
| `generate_smart_templates` | 智能模板生成 | `template_type`, `language`, `**kwargs` |

## 📚 资源

| 资源URI | 描述 |
|---------|------|
| `project://health` | 项目健康度摘要 |
| `collaboration://active` | 活跃协作会话列表 |
| `ai://capabilities` | AI能力说明 |

## 🎯 使用场景

### 代码审查
```python
# 深度代码分析
quality_report = client.call_tool("analyze_code_quality", {
    "file_path": "complex_module.py",
    "language": "python"
})

print(f"代码质量评分: {quality_report['quality_score']}/100")
print(f"复杂度评分: {quality_report['complexity_score']}")
print(f"发现问题: {len(quality_report['issues'])}个")
print(f"优化建议: {len(quality_report['suggestions'])}条")
```

### 重构指导
```python
# 获取重构建议
refactor_suggestions = client.call_tool("suggest_refactoring", {
    "file_path": "legacy_code.py",
    "focus_area": "all"
})

# 查看高优先级建议
high_priority = refactor_suggestions['priority_suggestions']
for suggestion in high_priority:
    print(f"建议: {suggestion['message']}")
    print(f"位置: 第{suggestion['line']}行")
    print(f"类型: {suggestion['type']}")
```

### 团队协作
```python
# 创建协作会话
session = client.call_tool("create_collaboration_session", {
    "session_name": "功能开发协作",
    "participants": ["Alice", "Bob", "Carol"]
})

session_id = session['session_id']

# 共享文件
client.call_tool("share_file_in_session", {
    "session_id": session_id,
    "file_path": "feature.py",
    "participant": "Alice"
})

# 同步变更
changes = client.call_tool("sync_collaboration_changes", {
    "session_id": session_id
})
```

### 项目健康监控
```python
# 全面健康度评估
health = client.call_tool("analyze_project_health", {
    "project_path": "/path/to/project",
    "include_history": True
})

print(f"项目总体健康度: {health['overall_score']:.1f}/100")
print(f"代码质量: {health['code_quality']:.1f}/100")
print(f"测试覆盖率: {health['test_coverage']:.1f}/100")
print(f"改进建议: {len(health['recommendations'])}条")
```

### 智能模板生成
```python
# 生成类模板
class_template = client.call_tool("generate_smart_templates", {
    "template_type": "class",
    "language": "python",
    "name": "DataProcessor"
})

print("生成的类模板:")
print(class_template['template_content'])

# 生成API模板
api_template = client.call_tool("generate_smart_templates", {
    "template_type": "api",
    "language": "python",
    "framework": "fastapi"
})
```

## 📊 AI分析能力

### 代码质量评估指标
- **复杂度分析**: 圈复杂度、嵌套深度、函数长度
- **可维护性**: 命名规范、文档完整性、模块耦合
- **可读性**: 代码风格、注释质量、结构清晰度
- **潜在问题**: 安全漏洞、性能瓶颈、错误模式

### 项目健康维度
- **代码质量** (25%): 整体代码质量评估
- **测试覆盖率** (20%): 单元测试和集成测试覆盖
- **依赖健康度** (20%): 依赖版本和安全性
- **安全评分** (20%): 安全漏洞和风险评估  
- **文档完整性** (15%): 文档覆盖率和质量

## 🎨 模板类型

### 代码模板
- **class**: Python/Java/C++类模板
- **function**: 函数/方法模板
- **test**: 单元测试模板
- **api**: Web API模板(FastAPI/Flask/Express)

### 配置模板  
- **config**: 应用配置模板
- **dockerfile**: Docker容器化模板
- **ci**: CI/CD流水线模板

### 文档模板
- **readme**: README文件模板
- **docs**: 技术文档模板

## 🔧 自定义配置

### 代码质量阈值
```python
# 自定义质量标准
QUALITY_THRESHOLDS = {
    "complexity_warning": 10,
    "complexity_error": 15,
    "line_length_limit": 120,
    "function_length_limit": 50
}
```

### 健康度权重
```python
# 自定义健康度计算权重
HEALTH_WEIGHTS = {
    "code_quality": 0.3,
    "test_coverage": 0.25,
    "dependency_health": 0.2,
    "security_score": 0.15,
    "documentation": 0.1
}
```

## 🚀 高级功能

### 批量分析
```python
# 批量分析多个文件
import glob

python_files = glob.glob("**/*.py", recursive=True)
for file_path in python_files:
    result = client.call_tool("analyze_code_quality", {
        "file_path": file_path,
        "language": "python"
    })
    if result['quality_score'] < 70:
        print(f"需要关注: {file_path} (评分: {result['quality_score']})")
```

### 持续监控
```python
# 设置项目健康度监控
import schedule
import time

def monitor_project_health():
    health = client.call_tool("analyze_project_health", {
        "project_path": "/path/to/project"
    })
    
    if health['overall_score'] < 70:
        print("⚠️  项目健康度预警!")
        for rec in health['recommendations']:
            print(f"- {rec}")

# 每天检查一次
schedule.every().day.at("09:00").do(monitor_project_health)

while True:
    schedule.run_pending()
    time.sleep(3600)
```

## 🤝 贡献指南

欢迎贡献！请遵循以下步骤：

1. **Fork项目** 
2. **创建特性分支**: `git checkout -b feature/amazing-feature`
3. **提交更改**: `git commit -m 'Add amazing feature'`
4. **推送分支**: `git push origin feature/amazing-feature`
5. **创建Pull Request**

### 开发设置
```bash
# 克隆项目
git clone https://github.com/your-org/ai-dev-partner-mcp.git
cd ai-dev-partner-mcp

# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 代码格式化
black .
isort .

# 类型检查
mypy .
```

## 📄 许可证

MIT License - 查看 [LICENSE](LICENSE) 文件了解详细信息。

## 🆘 支持

- 📧 **Email**: contact@ai-dev-partner.com
- 🐛 **Bug报告**: [GitHub Issues](https://github.com/your-org/ai-dev-partner-mcp/issues)
- 💡 **功能请求**: [Feature Requests](https://github.com/your-org/ai-dev-partner-mcp/discussions)
- 📚 **文档**: [完整文档](https://docs.ai-dev-partner.com)

## 🎉 致谢

感谢所有贡献者和开源社区的支持！

---

**让AI成为你最好的开发伙伴！** 🚀✨