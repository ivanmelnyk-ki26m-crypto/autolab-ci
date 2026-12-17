# AutoLab — мінімальний CI

Модуль `autolab/limits.py` перевіряє ліміти одного запуску (вимога NFR-03),
`tests/test_limits.py` — граничні тест-кейси TC-L01…TC-L09.
GitHub Actions запускає тести на кожен push у `main` і на кожен pull request.

Локально: `pip install pytest && pytest -v`
