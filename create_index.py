content = """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Главная</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <div class="container-fluid">
        <div class="row">
            <div class="col-md-2 bg-dark text-white p-3">
                <h4>Меню</h4>
                <a href="index.html" class="d-block p-2">Главная</a>
                <a href="catalog.html" class="d-block p-2">Категории</a>
                <a href="#" class="d-block p-2">Заказы</a>
                <a href="contacts.html" class="d-block p-2">Контакты</a>
            </div>
            <div class="col-md-10 p-4">
                <h1 class="text-center">Главная</h1>
                <p class="text-center text-muted">Вы находитесь на сайте, предназначенном для продажи товаров.</p>
                <div class="row mt-5">
                    <div class="col-md-4 mb-4">
                        <div class="card text-center">
                            <div class="card-body">
                                <h5 class="card-title">Товар 1</h5>
                                <h3 class="text-primary">$100</h3>
                                <p class="card-text small text-muted">10 users included, 2 GB of storage</p>
                                <button class="btn btn-outline-primary">Купить</button>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-4 mb-4">
                        <div class="card text-center">
                            <div class="card-body">
                                <h5 class="card-title">Товар 1</h5>
                                <h3 class="text-primary">$100</h3>
                                <p class="card-text small text-muted">10 users included, 2 GB of storage</p>
                                <button class="btn btn-outline-primary">Купить</button>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-4 mb-4">
                        <div class="card text-center">
                            <div class="card-body">
                                <h5 class="card-title">Товар 1</h5>
                                <h3 class="text-primary">$100</h3>
                                <p class="card-text small text-muted">10 users included, 2 GB of storage</p>
                                <button class="btn btn-outline-primary">Купить</button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>"""

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
print('index.html создан!')
