# 项目文件重组说明

## 已完成的工作

1. ✅ 创建了新的目录结构：
   - `白马非马app/src/` - 源代码目录
   - `白马非马app/src/assets/` - 资源文件目录
   - `白马非马app/build/` - 打包输出目录
   - `白马非马app/installer/` - 安装程序配置目录

2. ✅ 已创建的基础文件：
   - `src/assets/config.json` - 配置文件
   - `src/assets/brain_teasers.json` - 脑筋急转弯题目
   - `src/assets/爱心.py` - 爱心特效脚本
   - `requirements.txt` - 依赖列表

## 需要手动完成的工作

由于文件较大，请运行以下Python脚本完成完整重组：

```bash
python complete_reorganize.py
```

或者手动执行以下步骤：

### 1. 复制主程序文件
```bash
copy 白马工作小助手.py 白马非马app\src\main.py
```

### 2. 更新 main.py 中的 resource_path 函数

将以下代码：
```python
def resource_path(relative_path):
    """获取资源文件的绝对路径（支持PyInstaller打包）"""
    if getattr(sys, 'frozen', False):
        base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)
```

替换为：
```python
def resource_path(relative_path):
    """获取资源文件的绝对路径（支持PyInstaller打包）"""
    if getattr(sys, 'frozen', False):
        base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    else:
        # 新结构：资源文件在assets目录下
        base_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
    return os.path.join(base_path, relative_path)
```

### 3. 复制资源文件夹
```bash
xcopy /E /I 白马造型 白马非马app\src\assets\白马造型
```

### 4. 复制功能模块文件
将以下文件复制到 `白马非马app/src/` 目录：
- assistant_features.py
- command_executor.py
- work_assistant_features.py
- work_tools.py
- work_tools_dialogs.py
- work_assistant_tools.py
- local_ai.py
- model_selector.py
- visual_effects.py
- game_systems.py
- game_dialogs.py
- shop_items_new.py

## 最终目录结构

```
白马非马app/
├── src/
│   ├── main.py          # 主程序入口
│   ├── [功能模块文件]
│   └── assets/          # 资源文件夹
│       ├── icon.ico     # 应用图标（待添加）
│       ├── config.json
│       ├── brain_teasers.json
│       ├── online_games_config.json
│       ├── 爱心.py
│       └── 白马造型/
├── requirements.txt     # 依赖列表
├── build/               # 打包输出目录
└── installer/           # 安装程序配置
```

## 运行方式

重组完成后，从项目根目录运行：
```bash
cd 白马非马app
python src/main.py
```

