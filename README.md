# devtool-py-dockerfile-slim-linter — Dockerfile Security & Image Size Optimization Auditor

> Audits Dockerfiles for :latest unpinned tags, missing non-root USER, apt cache leaks, ADD vs COPY misuse, and scores container hygiene from 0 to 100.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Audits Dockerfiles for :latest unpinned tags, missing non-root USER, apt cache leaks, ADD vs COPY misuse, and scores container hygiene from 0 to 100.

**AR (مدقق ملفات Dockerfile لتقليل حجم الصور وسد الثغرات الأمنية):** يفحص ملفات Dockerfile لكشف تشغيل الجذر root، عدم تثبيت الإصدارات، وتضخم الطبقات مع تقييم أمني من 100.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-dockerfile-slim-linter.git
cd devtool-py-dockerfile-slim-linter
python core.py ./Dockerfile
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-dockerfile-slim-linter)
