# WishList

[![CI](https://github.com/yehorh/wishlist-app/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/yehorh/wishlist-app/actions/workflows/ci.yml)

Власник створює список бажань і ділиться посиланням з гостями. Гість може зарезервувати подарунок, щоб інші бачили, що його вже обрали.

[Резервування подарунка](docs/diagrams/reservation.png)

## Architecture

[Use Case](docs/diagrams/use_case.png) · [Class](docs/diagrams/class.png) · [Sequence](docs/diagrams/sequence_reservation.png)

## Перевірка

Python 3.12 · `python -m pip install -r requirements-test.txt` · `python -m pytest -v --cov=app --cov=store --cov-fail-under=90`

[Запуск і обмеження](DEPLOY.md) · [Портфоліо](docs/PROJECT_PORTFOLIO.md)
