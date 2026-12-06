Завдання 1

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

Завдання 4

1 Створив папку compose-app

<img width="622" height="255" alt="image" src="https://github.com/user-attachments/assets/c6ddf1bf-ab5b-4ab1-a62b-fd09c1009f1c" />

2 Створив два сервіси

backend (Python Flask):

app.py 

<img width="564" height="782" alt="image" src="https://github.com/user-attachments/assets/d4f5d76f-0c80-4199-a186-6a10c9754cad" />

requirements.txt

<img width="550" height="78" alt="image" src="https://github.com/user-attachments/assets/1737a467-0c98-4881-9abe-dcee29cc3c9a" />

Dockerfile

<img width="527" height="155" alt="image" src="https://github.com/user-attachments/assets/8657f936-3923-4a82-a330-636dde399e07" />

db (PostgreSQL):

docker-compose.yml

<img width="556" height="496" alt="image" src="https://github.com/user-attachments/assets/c2d66265-68cb-49a4-99e5-0e96488c270d" />

3 Запустив: docker compose up

<img width="987" height="970" alt="image" src="https://github.com/user-attachments/assets/143ce789-7a48-4161-9e8e-42e41a098b16" />

<img width="994" height="963" alt="image" src="https://github.com/user-attachments/assets/7880bcee-dc85-4f73-8806-7b5675caf0f8" />

<img width="996" height="572" alt="image" src="https://github.com/user-attachments/assets/45b67a7a-d349-4aaf-8208-fe263ddbc10c" />

<img width="1134" height="212" alt="image" src="https://github.com/user-attachments/assets/a8445dee-8d2b-4c15-bf86-48ce6e540fc3" />

Завдання 5: 

Спрощена діаграма C4:

<img width="1421" height="770" alt="image" src="https://github.com/user-attachments/assets/1c404c8d-48e3-401e-8fa7-ffb3bb9024b1" />


