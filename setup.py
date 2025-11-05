"""
Setup script for pyUPscale
"""

from setuptools import setup, find_packages
import os

# Read README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    requirements = []
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line and not line.startswith("#"):
                requirements.append(line)
    return requirements

setup(
    name="pyupscale",
    version="1.0.0",
    author="pyUPscale Contributors",
    author_email="",  # Add your email if needed
    description="Image upscaling application with GUI supporting up to 8K resolution",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/YOUR_USERNAME/pyUPscale",  # Update with your GitHub URL
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Graphics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": [
            "pyupscale=main:main",
        ],
    },
    keywords="image upscaling, super-resolution, image processing, 8K, GUI, tkinter",
    project_urls={
        "Bug Reports": "https://github.com/YOUR_USERNAME/pyUPscale/issues",
        "Source": "https://github.com/YOUR_USERNAME/pyUPscale",
        "Documentation": "https://github.com/YOUR_USERNAME/pyUPscale#readme",
    },
)

