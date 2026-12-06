<img width="664" height="169" alt="image" src="https://github.com/user-attachments/assets/b018f29b-544f-4366-831b-582df2c19779" />Завдання 1

1 Встановлено Docker Desktop

2 Запустив базовий контейнер: docker run hello-world 

<img width="765" height="622" alt="image" src="https://github.com/user-attachments/assets/14f14451-5063-413a-a007-48f53aa16a28" />

3 Перевірив список контейнерів: docker ps -a

<img width="1015" height="91" alt="image" src="https://github.com/user-attachments/assets/b1b0c1e1-332d-4c68-b751-dcedea62f8b2" />

4 Видалив контейнер: docker rm sleepy_chaplygin

<img width="475" height="42" alt="image" src="https://github.com/user-attachments/assets/54ea0a62-90d9-4c8f-9047-8c7af6a024e0" />

5 Видалив образ: docker rmi hello-world

<img width="739" height="63" alt="image" src="https://github.com/user-attachments/assets/017ed6da-2945-445c-a81a-939599a80b9f" />

Завдання 2

1 Запустив контейнер із вебсервером: docker run -d -p 8080:80 nginx

<img width="732" height="292" alt="image" src="https://github.com/user-attachments/assets/8520941a-7b81-4b59-8a3c-17bd4d49aa66" />

2 Відкрив браузер і перейшов на http://localhost:8080

<img width="1144" height="374" alt="image" src="https://github.com/user-attachments/assets/1d85b71b-95ba-41ef-9f11-4e11d5c4e882" />

3 Створив index.html

<img width="621" height="668" alt="image" src="https://github.com/user-attachments/assets/49bbee1a-fbc7-4acb-a84b-7b66d24310af" />

4 Зупинив і видалив вже працюючий контейнер 

<img width="1264" height="146" alt="image" src="https://github.com/user-attachments/assets/af287c4d-b363-4caf-961c-dab0b745097e" />

5 Змонтував директорію через volume: docker run -d -p 8080:80 -v ${PWD}/site:/usr/share/nginx/html nginx

<img width="940" height="43" alt="image" src="https://github.com/user-attachments/assets/a9617b0b-0856-468b-904f-d29c2fe1d549" />

6 Змінив конфігурацію сторінки

<img width="906" height="505" alt="image" src="https://github.com/user-attachments/assets/6ae316ba-7287-4675-9765-bd81c1c14c18" />

Завдання 3

1 Створив простий файл app.py

2 Написав Dockerfile

3 Побудував образ: docker build -t my-python-app .

<img width="985" height="577" alt="image" src="https://github.com/user-attachments/assets/21c2a84d-d4d9-41da-bc39-e997f7973370" />

4 Запустив контейнер: docker run my-python-app

<img width="644" height="49" alt="image" src="https://github.com/user-attachments/assets/df297a99-736a-488f-ac31-606446a327d5" />



