from peewee import *
from pymysql import MySQLError
import pymysql, bcrypt, datetime, random


DB_HOST     = 'localhost'
DB_PORT     = 3306
DB_USERNAME = 'root'
DB_PASSWORD = 'root'
DB_NAME     = 'db'

db = MySQLDatabase('db', user='root', password='root', host='localhost', port=3306)

class BaseModel(Model):
    class Meta:
        database = db

class Role(BaseModel):
    name = CharField()

class Users(BaseModel):
    username = TextField()
    password = CharField()
    role_id = ForeignKeyField(Role)

    def hashed_password(self,password):
        self.password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        

class News(BaseModel):
    title = CharField()
    description = CharField()
    author = CharField()
    created_at = DateField(default=datetime.datetime.now())

class Comments(BaseModel):
    news = ForeignKeyField(News,on_delete="CASCADE")
    author_comments = CharField()
    description = CharField()
    created_at = DateField(default=datetime.datetime.now())


def init_database():
    '''Creating database if it does not exists'''
    try:
        connection = pymysql.connect(
            host=DB_HOST,
            user=DB_USERNAME, 
            password=DB_PASSWORD 
        )

        with connection.cursor() as cursor:
            cursor.execute(f'CREATE DATABASE IF NOT EXISTS {DB_NAME}')

        print(f'Database {DB_NAME} is initialized!')
    except MySQLError as e:
        print(f"Error creating database: {e}")
    finally:
        connection.close()

# def generate_test_data():
#     """Генерация тестовых данных"""
    
#     # Очищаем существующие данные (опционально)
#     Comments.delete().execute()
#     News.delete().execute()
#     Users.delete().execute()
#     Role.delete().execute()
    
#     # 1. Создаем роли
#     roles_data = [
#         {'name': 'Администратор'},
#         {'name': 'Редактор'},
#         {'name': 'Пользователь'},
#         {'name': 'Модератор'}
#     ]
    
#     roles = {}
#     for role_data in roles_data:
#         role = Role.create(**role_data)
#         roles[role_data['name']] = role
#         print(f"Создана роль: {role.name}")
    
#     # 2. Создаем пользователей
#     users_data = [
#         {'username': 'admin', 'password': 'admin123', 'role': 'Администратор'},
#         {'username': 'editor1', 'password': 'editor123', 'role': 'Редактор'},
#         {'username': 'editor2', 'password': 'editor456', 'role': 'Редактор'},
#         {'username': 'user1', 'password': 'user123', 'role': 'Пользователь'},
#         {'username': 'user2', 'password': 'user456', 'role': 'Пользователь'},
#         {'username': 'moderator1', 'password': 'moderator123', 'role': 'Модератор'},
#         {'username': 'ivanov', 'password': 'ivanov123', 'role': 'Пользователь'},
#         {'username': 'petrov', 'password': 'petrov123', 'role': 'Пользователь'}
#     ]
    
#     users = {}
#     for user_data in users_data:
#         user = Users(
#             username=user_data['username'],
#             role_id=roles[user_data['role']]
#         )
#         user.hashed_password(user_data['password'])
#         user.save()
#         users[user_data['username']] = user
#         print(f"Создан пользователь: {user.username} ({user_data['role']})")
    
#     # 3. Создаем новости
#     news_titles = [
#         "Новые технологии в IT",
#         "Открытие нового парка в городе", 
#         "Спортивные достижения нашей команды",
#         "Культурные события недели",
#         "Экономические новости",
#         "Научные открытия 2024",
#         "Образовательные программы",
#         "Экологические инициативы"
#     ]
    
#     news_descriptions = [
#         "Современные технологии стремительно развиваются, предлагая новые решения для бизнеса и повседневной жизни.",
#         "В центре города открылся новый парк с современной инфраструктурой для отдыха и развлечений.",
#         "Наша спортивная команда достигла значительных успехов в международных соревнованиях.",
#         "На этой неделе в городе пройдет множество культурных мероприятий для всех возрастов.",
#         "Эксперты анализируют текущую экономическую ситуацию и дают прогнозы на будущее.",
#         "Ученые представили революционные открытия, которые могут изменить наше будущее.",
#         "Новые образовательные программы позволяют получить актуальные знания и навыки.",
#         "Городские власти реализуют новые экологические проекты для улучшения качества жизни."
#     ]
    
#     authors = ['admin', 'editor1', 'editor2']
    
#     news_articles = {}
#     for i, title in enumerate(news_titles):
#         news = News.create(
#             title=title,
#             description=news_descriptions[i],
#             author=random.choice(authors),
#             created_at=datetime.datetime.now() - datetime.timedelta(days=random.randint(0, 30))
#         )
#         news_articles[title] = news
#         print(f"Создана новость: {news.title}")
    
#     # 4. Создаем комментарии
#     comments_texts = [
#         "Отличная статья! Очень информативно.",
#         "Спасибо за интересный материал.",
#         "Есть вопросы по некоторым моментам, можно уточнить?",
#         "Полностью согласен с автором!",
#         "Интересная точка зрения, но я бы добавил...",
#         "Ждем продолжения этой темы!",
#         "Очень актуальная тема в наше время.",
#         "Хотелось бы больше конкретных примеров.",
#         "Отлично написано, легко читается!",
#         "Есть над чем подумать после прочтения.",
#         "Спасибо за глубокий анализ проблемы.",
#         "Интересно узнать мнение других читателей.",
#         "Материал полезный, взял на заметку.",
#         "Хорошо структурированная информация.",
#         "Познавательно и интересно!"
#     ]
    
#     comment_authors = ['user1', 'user2', 'ivanov', 'petrov', 'moderator1']
    
#     # Создаем по 2-4 комментария для каждой новости
#     for news in news_articles.values():
#         num_comments = random.randint(2, 4)
#         for _ in range(num_comments):
#             comment = Comments.create(
#                 news=news,
#                 author_comments=random.choice(comment_authors),
#                 description=random.choice(comments_texts),
#                 created_at=news.created_at + datetime.timedelta(days=random.randint(1, 5))
#             )
#             print(f"Создан комментарий от {comment.author_comments} к новости '{news.title}'")
    
#     print("\n" + "="*50)
#     print("ТЕСТОВЫЕ ДАННЫЕ УСПЕШНО СОЗДАНЫ!")
#     print("="*50)
    
#     # Выводим статистику
#     print(f"Ролей создано: {Role.select().count()}")
#     print(f"Пользователей создано: {Users.select().count()}")
#     print(f"Новостей создано: {News.select().count()}")
#     print(f"Комментариев создано: {Comments.select().count()}")

# Инициализация и запуск
init_database()
db.connect()
db.create_tables([Users, Role, News, Comments])

# Генерируем тестовые данные
# generate_test_data()

