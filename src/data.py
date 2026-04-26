GENERAL_URL = "https://qa-scooter.praktikum-services.ru/"
CREATE_COURIER_URL = GENERAL_URL + "/api/v1/courier"
DELETE_COURIER_URL = GENERAL_URL + "/api/v1/courier/"  # /api/v1/courier/:id
LOGIN_COURIER_URL = GENERAL_URL + "/api/v1/courier/login"
CREATE_ORDER_URL = GENERAL_URL + "/api/v1/orders"
ORDERS_LIST_URL = GENERAL_URL + "/api/v1/orders"

OK_RESPONSE_TEXT = '{"ok":true}'
LOGIN_BUSY_TEXT = (
    '{"code":409,"message":"Этот логин уже используется. Попробуйте другой."}'
)

NOT_ALL_DATA_TEXT = (
    '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'
)
NOT_ALL_DATA_TEXT_LOGIN = '{"code":400,"message":"Недостаточно данных для входа"}'

NO_SUCH_USER_TEXT = '{"code":404,"message":"Учетная запись не найдена"}'

ALLURE_RESULT_CORRECT_TEXT = "Текст ответа корректный"
ALLURE_RESULT_CORRECT_CODE = "Код ответа корректный"