# week_8_exe



![Version](https://img.shields.io/badge/version-1.0.0-green.svg)

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)

## Features

- Library Management
- Adding, updating, viewing, and deleting books
- Convenient access via endpoints

### Tech Stack

- **python mysql**

## Installation

```bash
git clone https://github.com/yossi-lerer/week_8_exe.git
cd week_8_exe
python -m venv .venv && source .venv/Scripts/activate && pip install -r requirements.txt
docker run --name kodkod-mysql `
  -e MYSQL_ROOT_PASSWORD=kodkod `
  -e MYSQL_DATABASE=school `
  -p 3306:3306 -d mysql:8.4
```

## Usage

```bash
uvicorn main:app
```

- once the project is running, the API routes will be available; you can test them at http://127.0.0.1:8000/docs if running locally.
- Success codes 200
---

Made with ❤ by [yossi-lerer](https://github.com/yossi-lerer)