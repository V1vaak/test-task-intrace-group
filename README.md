# Test Task

## 1. Установка зависимостей

#### 1.1 Создаем виртуальное окружение

##### Linux / macOS

```bash
python3 -m venv venv
```

##### Windows

```bash
python -m venv venv
```

---

#### 1.2 Активация виртуального окружения

##### Linux / macOS

```bash
source venv/bin/activate
```

##### Windows

```bash
venv\Scripts\activate
```

#### 1.3 Установка зависимостей

```bash
pip install -r beautifulsoup4 httpx pytest pytest-asyncio
```

## 2. Запуск тестов

В корне проекта выполнить:

```bash
pytest
```

Для более подробного вывода:

```bash
pytest -v
```
