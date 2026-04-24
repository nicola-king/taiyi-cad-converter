# 太一 CAD 转换工具

> **版本**: 1.0.0 | **许可**: MIT | **完全开源免费**

## 快速开始

```bash
pip install taiyi-cad-converter
```

```python
from taiyi_cad_converter import CADConverter

converter = CADConverter()

# 单个转换
output = converter.convert_dwg_to_dxf("input.dwg", "output.dxf")

# 验证 DXF
info = converter.verify_dxf("output.dxf")
print(f"有效：{info['valid']}")
print(f"实体数：{info.get('total_entities', 0)}")

# 批量转换
results = converter.batch_convert("./dwg_folder/", "./dxf_output/")
print(f"统计：{converter.get_stats()}")
```

## 依赖工具

| 工具 | 许可 | 用途 |
|------|------|------|
| LibreCAD | GPL-2.0 | DWG → DXF 转换 |
| FreeCAD | GPL-3.0 | DWG → DXF 转换 (备选) |
| ezdxf | MIT | DXF 验证/处理 |

## 功能

- ✅ DWG → DXF 自动转换
- ✅ DXF 文件验证
- ✅ 批量转换支持
- ✅ 实体统计
- ✅ 完全开源免费

## 许可

MIT License
