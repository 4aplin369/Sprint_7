GENERAL_URL = "https://qa-scooter.praktikum-services.ru/"
CREATE_COURIER_URL = GENERAL_URL + "/api/v1/courier"
DELETE_COURIER_URL = GENERAL_URL + "/api/v1/courier/"  # /api/v1/courier/:id
LOGIN_COURIER_URL = GENERAL_URL + "/api/v1/courier/login"


OK_RESPONSE_TEXT = '{"ok":true}'
LOGIN_BUSY_TEXT = (
    '{"code":409,"message":"Этот логин уже используется. Попробуйте другой."}'
)

NOT_ALL_DATA_TEXT =  '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'
