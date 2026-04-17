import requests  # Подключаем библиотеку requests, чтобы отправлять HTTP-запросы к API
from urllib.parse import quote

class ImgAPI:
    def download_image(self, prompt):
    # Создаём функцию download_image.
    # Она принимает один параметр: prompt.
    # промпт - это текстовое описание картинки, которую нужно сгенерировать.

    encoded_prompt = quote(prompt)

    url = f"https://image.pollinations.ai/image/{encoded_prompt}"
    # Создаём адрес запроса.
    # Внутрь URL подставляется значение переменной prompt.
    # Именно по этому адресу мы обращаемся к сервису генерации изображений.

    response = requests.get(url)
    # Отправляем GET-запрос на сервер.
    # В ответ сервер должен вернуть данные изображения.

    with open('generated_image.jpg', 'wb') as file:
        # Открываем файл generated_image.jpg в режиме записи байтов.
        # Режим wb нужен, потому что изображение - это бинарные данные, а не обычный текст.

        file.write(response.content)
        # Записываем в файл содержимое ответа сервера.
        # response.content содержит байты изображения.

    print('Image downloaded!')
    # Выводим сообщение в консоль, чтобы пользователь понял, что программа завершила работу.
    return "generate_img.png"

api = ImgAPI()

if __name__ == '__main__':
    api = ImgAPI()
    api.download_image("a_cozy_pixel_art_robot_and_bee_in_a_digital_garden_8-bit_warm_stardew_valley_vibes")
# Вызываем функцию и передаём в неё prompt.
# После запуска программа отправит запрос и сохранит изображение в файл.
