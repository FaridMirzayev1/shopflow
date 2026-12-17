# ShopFlow

Kiçik onlayn mağaza layihəsi (Python, yalnız standart kitabxana).
Trunk-Based Development, GitFlow və GitHub Flow strategiyalarını praktikada göstərmək üçün hazırlanıb.

## Struktur

- `products.py`: məhsul kataloqu
- `cart.py`: səbət (əlavə et, sil, ara cəm)
- `payment.py`: ödəniş (vergi hesablanması)
- `app.py`: demo proqram
- `tests/`: avtomatik testlər
- `.github/workflows/ci.yml`: GitHub Actions CI

## İşlətmək

```
python app.py
python -m unittest discover -s tests -t .
```
