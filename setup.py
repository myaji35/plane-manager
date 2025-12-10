#!/usr/bin/env python3
"""
Plane Manager 패키지 설정
pip install로 설치 가능하도록 만들기
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="plane-manager",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="범용 Plane 프로젝트 관리 도구",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/plane-manager",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    install_requires=[
        # schedule은 선택사항
    ],
    extras_require={
        "scheduler": ["schedule>=1.1.0"],
    },
    entry_points={
        "console_scripts": [
            "plane-manager=plane_manager:main",
            "plane-update=auto_update:main",
        ],
    },
    package_data={
        "": ["*.json", "*.md"],
    },
)