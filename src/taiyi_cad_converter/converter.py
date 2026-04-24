#!/usr/bin/env python3
"""
CAD 自动转换脚本 - 纯开源免费方案

功能:
- DWG → DXF 自动转换 (使用 LibreCAD)
- DXF 处理/验证 (使用 ezdxf)
- 批量转换支持
- 完全开源免费 (GPL/MIT 许可)
"""

import os
import subprocess
import argparse
from pathlib import Path
from typing import List, Tuple
import json

try:
    import ezdxf
    EZDXF_AVAILABLE = True
except ImportError:
    EZDXF_AVAILABLE = False

class CADConverter:
    """CAD 转换器"""
    
    def __init__(self, librecad_cmd: str = "librecad", freecad_cmd: str = "freecad"):
        self.librecad_cmd = librecad_cmd
        self.freecad_cmd = freecad_cmd
        self.converted_count = 0
        self.failed_count = 0
    
    def convert_dwg_to_dxf(self, input_path: str, output_path: str = None) -> str:
        """DWG → DXF 转换"""
        if output_path is None:
            output_path = str(Path(input_path).with_suffix('.dxf'))
        
        # 尝试 LibreCAD
        try:
            cmd = [self.librecad_cmd, input_path, output_path]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            if result.returncode == 0 and Path(output_path).exists():
                self.converted_count += 1
                return output_path
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        
        # 尝试 FreeCAD
        try:
            cmd = [self.freecad_cmd, input_path, output_path]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            if result.returncode == 0 and Path(output_path).exists():
                self.converted_count += 1
                return output_path
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        
        self.failed_count += 1
        raise RuntimeError(f"转换失败：{input_path}")
    
    def verify_dxf(self, dxf_path: str) -> dict:
        """验证 DXF 文件"""
        if not EZDXF_AVAILABLE:
            return {"valid": False, "error": "ezdxf 未安装"}
        
        try:
            doc = ezdxf.readfile(dxf_path)
            msp = doc.modelspace()
            
            entities = {
                "LINE": 0, "CIRCLE": 0, "ARC": 0, "POLYLINE": 0,
                "LWPOLYLINE": 0, "TEXT": 0, "MTEXT": 0, "SPLINE": 0
            }
            
            for entity in msp:
                etype = entity.dxf.dxftype()
                if etype in entities:
                    entities[etype] += 1
            
            self.converted_count += 1
            return {
                "valid": True,
                "version": str(doc.dxfversion),
                "entities": entities,
                "total_entities": sum(entities.values())
            }
        except Exception as e:
            self.failed_count += 1
            return {"valid": False, "error": str(e)}
    
    def batch_convert(self, input_dir: str, output_dir: str = None) -> List[dict]:
        """批量转换"""
        if output_dir is None:
            output_dir = input_dir + "_output"
        
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        results = []
        dwg_files = list(Path(input_dir).glob("*.dwg"))
        
        for dwg_file in dwg_files:
            output_path = str(Path(output_dir) / f"{dwg_file.stem}.dxf")
            try:
                self.convert_dwg_to_dxf(str(dwg_file), output_path)
                results.append({
                    "input": str(dwg_file),
                    "output": output_path,
                    "status": "success"
                })
            except Exception as e:
                results.append({
                    "input": str(dwg_file),
                    "output": None,
                    "status": "failed",
                    "error": str(e)
                })
        
        return results
    
    def get_stats(self) -> dict:
        """获取转换统计"""
        return {
            "converted": self.converted_count,
            "failed": self.failed_count,
            "total": self.converted_count + self.failed_count
        }
