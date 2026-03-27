# API Test Framework для JSONPlaceholder

Фреймворк для автоматизированного тестирования REST API [JSONPlaceholder](https://jsonplaceholder.typicode.com) с использованием слоистой архитектуры, Allure отчетности и логирования.

## Установка

`python -m venv venv`  
`venv\Scripts\activate`          # Windows  
`source venv/bin/activate`       # Linux/Mac  
`pip install -r requirements.txt`  

## Запуск тестов и отчетов

`pytest --alluredir=allure-results -v`  
`pytest test/test_posts.py -v`  
`pytest test/test_posts.py::TestPostsAPI::test_get_all_posts -v`  
`allure serve allure-results`  
