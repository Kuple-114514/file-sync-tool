#!/usr/bin/env python3
"""文件同步工具"""
import os
import shutil
import hashlib
from pathlib import Path

def get_file_hash(filepath):
    """获取文件哈希"""
    with open(filepath, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

def sync_folders(src, dst):
    """同步文件夹"""
    src_path = Path(src)
    dst_path = Path(dst)
    
    if not src_path.exists():
        print(f"源文件夹不存在: {src}")
        return
    
    dst_path.mkdir(parents=True, exist_ok=True)
    
    # 遍历源文件夹
    for src_file in src_path.rglob('*'):
        if src_file.is_file():
            rel_path = src_file.relative_to(src_path)
            dst_file = dst_path / rel_path
            
            # 创建目标目录
            dst_file.parent.mkdir(parents=True, exist_ok=True)
            
            # 检查是否需要复制
            if not dst_file.exists() or get_file_hash(src_file) != get_file_hash(dst_file):
                shutil.copy2(src_file, dst_file)
                print(f"已同步: {rel_path}")
    
    print("同步完成!")

if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3:
        sync_folders(sys.argv[1], sys.argv[2])
    else:
        print("用法: python sync.py <源文件夹> <目标文件夹>")
