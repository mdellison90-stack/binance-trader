#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Setup script for binance-trader package."""

from setuptools import setup, find_packages
import os

# Read the long description from README
readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
with open(readme_path, 'r') as f:
    long_description = f.read()

setup(
    name='binance-trader',
    version='0.2.0',
    description='Experimental bot for auto trading the binance.com exchange',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='yasinkuyu',
    license='MIT',
    url='https://github.com/yasinkuyu/binance-trader',
    
    # Package discovery
    packages=['app'],
    
    # Entry points for command-line scripts
    entry_points={
        'console_scripts': [
            'binance-trader=trader:main',
            'binance-balance=balance:main',
        ],
    },
    
    # Python version requirement
    python_requires='>=3.0',
    
    # Dependencies
    install_requires=[
        'requests',
    ],
    
    # Classifiers
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Topic :: Office/Business :: Financial :: Investment',
    ],
)
