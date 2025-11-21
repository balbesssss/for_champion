from tkinter import * 
from tkinter.messagebox import askyesno
from tkinter import ttk
from db import *


root = Tk()
root.geometry("750x500") 


notebook = ttk.Notebook()
notebook.pack(fill=BOTH)

frame1 = ttk.Frame(notebook)
frame2 = ttk.Frame(notebook)
frame3 = ttk.Frame(notebook)
frame4 = ttk.Frame(notebook)

frame1.pack(expand=True)
frame2.pack(expand=True)
frame3.pack(expand=True)
frame4.pack(expand=True)


notebook.add(frame1, text="Пользователи")
notebook.add(frame2, text="Роли")
notebook.add(frame3, text="Новости")
notebook.add(frame4, text="Комментарии")

columns = ["id","username", "password","role"]

users = Users.select()
peoples = []
for user in users:
    peoples.append([user.id,user.username, user.password, user.role_id])

tree = ttk.Treeview(columns=columns, show="headings", selectmode="browse")
tree.pack(fill=BOTH, expand=1)

tree.heading("id", text="id")
tree.heading("username", text="имя")
tree.heading("password", text="пароль")
tree.heading("role", text="роль")

for person in peoples:
    tree.insert("", END, values=person)


def switch_table(event):
    global tree
    if notebook.index(notebook.select()) == 1:
        tree.destroy()
        roles = []
        for role in Role.select():
            roles.append([role.id,role.name])
        columns = ["id","role"]
        tree = ttk.Treeview(columns=columns, show="headings", selectmode="browse")
        tree.pack(fill=BOTH,expand=True)

        tree.heading("id", text="id")
        tree.heading("role", text="роль")

        for role in roles:
            tree.insert("", END, values=role)
        tree.column("#1", stretch=NO, width=40)
        tree.column("#2", stretch=NO, width=100)
        tree.bind('<Button-1>', on_click_table_1)
        button_of_add = ttk.Button(text="Добавить роль", command=add_role_in_db)
        button_of_add.pack()
    
    if notebook.index(notebook.select()) == 2:
        tree.destroy()
        news = []
        for new in News.select():
            news.append([new.id,new.title,new.description,new.author,new.created_at])
        columns = ["id","title","description","author","created_at"]
        tree = ttk.Treeview(columns=columns, show="headings", selectmode="browse")
        tree.pack(fill=BOTH,expand=True)

        tree.heading("id", text="id")
        tree.heading("title", text="Название")
        tree.heading("description", text="Описание")
        tree.heading("author", text="Автор")
        tree.heading("created_at", text="Дата создание")
        tree.column("#1", stretch=NO, width=40)
        tree.column("#2", stretch=NO, width=100)
        tree.column("#3", stretch=NO, width=350)
        tree.column("#4",stretch=NO, width=100)
        tree.column("#5",stretch=NO, width=100)
    
        for new in news:
            tree.insert("", END, values=new)
        tree.bind('<Button-1>', on_click_table_2)

    if notebook.index(notebook.select()) == 3:
        tree.destroy()
        comments = []
        for comment in Comments.select():
            comments.append([comment.id,comment.news.title,comment.author_comments,comment.description ,comment.created_at])
        columns = ["id","news","author_comments","description","created_at"]
        tree = ttk.Treeview(columns=columns, show="headings", selectmode="browse")
        tree.pack(fill=BOTH,expand=True)

        tree.heading("id", text="id")
        tree.heading("news", text="Название")
        tree.heading("author_comments", text="Автор комментария")
        tree.heading("description", text="Описание")
        tree.heading("created_at", text="Дата создание")
        tree.column("#1", stretch=NO, width=40)
        tree.column("#2", stretch=NO, width=170)
        tree.column("#3", stretch=NO, width=130)
        tree.column("#4",stretch=NO, width=350)
        tree.column("#5",stretch=NO, width=100)
    
        for comment in comments:
            tree.insert("", END, values=comment)
        tree.bind('<Button-1>', on_click_table_3)

    if notebook.index(notebook.select()) == 0:
        tree.destroy()

        columns = ["id","username", "password","role"]

        users = Users.select()

        peoples = []
        for user in users:
            peoples.append([user.id,user.username, user.password, user.role_id.name])

        tree = ttk.Treeview(columns=columns, show="headings", selectmode="browse")

        tree.pack(fill=BOTH, expand=1)

        for person in peoples:
            tree.insert("", END, values=person)

        tree.heading("id", text="id")
        tree.heading("username", text="имя")
        tree.heading("password", text="пароль")
        tree.heading("role", text="роль")
        tree.column("#1", stretch=NO, width=70)
        tree.column("#2", stretch=NO, width=100)
        tree.column("#3", stretch=NO, width=200)
        tree.column("#4",stretch=NO, width=100)
        tree.bind('<Button-1>', on_click_table_0)
        button_of_add = ttk.Button(text="Добавить пользователя", command=add_users_in_db)
        button_of_add.pack()

def add_users_in_db():
    child = Toplevel()
    child.geometry("200x200")
    text_username = Label(child,text="username").pack()
    entry_username = Entry(child)
    entry_username.pack()
    text_password = Label(child,text="password").pack()
    entry_password = Entry(child)
    entry_password.pack()
    text_role = Label(child,text="роль").pack()
    roles = ["Администратор","Редактор","Пользователь","Гость"]
    cb = ttk.Combobox(child,values=roles)
    cb.pack()

    def get_data():
        user_data = [entry_username.get(), entry_password.get(),cb.get()]
        role = Role.get(Role.name == user_data[-1])
        peolpe = Users(username=user_data[0],role_id=role)
        peolpe.hashed_password(user_data[1])
        user_data[1] = peolpe.password
        peolpe.save()
        user_data.insert(0,peolpe.id)
        tree.insert("",0,values=user_data)

    button_confirm = ttk.Button(child,text="Добавить",command=get_data)
    button_confirm.pack()


def add_role_in_db():
    child = Toplevel()
    child.geometry("200x200")
    text_role = Label(child,text="username").pack()
    entry_role = Entry(child)
    entry_role.pack()

    def get_data():
        role = Role.get(Role.name == entry_role.get())
        tree.insert("",0,values=(role.id,role.name))

    button_confirm = ttk.Button(child,text="Добавить",command=get_data)
    button_confirm.pack()
        
        
def on_click_table_0(event):
    item = tree.identify_row(event.y)
    if item:
        x = event.x_root
        y = event.y_root
        
        new_window = Toplevel(root)
        new_window.title("Действия с записью")
        new_window.geometry(f"300x200+{x}+{y}")
        new_window.resizable(False, False)  
        
        values = tree.item(item, 'values')
        
        Label(new_window, text=f"Действия с записью:").pack()
        Label(new_window, text=f"Пользователь: {values[1]}").pack()
        
        def edit_user():
            new_window.destroy()
            
            edit_window = Toplevel(root)
            edit_window.title("Редактирование пользователя")
            edit_window.geometry("300x250")
            
            Label(edit_window, text="Редактирование пользователя").pack()
            
            Label(edit_window, text="Username:").pack()
            entry_username = Entry(edit_window, width=30)
            entry_username.insert(0, values[1]) 
            entry_username.pack()
            
            Label(edit_window, text="Password:").pack()
            entry_password = Entry(edit_window, width=30, show="*")
            entry_password.pack()
            
            def save_changes():
                new_username = entry_username.get()
                new_password = entry_password.get()
                if new_username and new_password:
                    user = Users.get(Users.username == values[1])
                    user.username = new_username
                    user.password = new_password
                    user.hashed_password(new_password)
                    user.save()
                    tree.item(item, values=(values[0],new_username, str(user.password)[2:],user.role_id.name))
                    edit_window.destroy()
            
            Button(edit_window, text="Сохранить", command=save_changes, width=15).pack(pady=10)
            Button(edit_window, text="Отмена", command=edit_window.destroy, width=15).pack(pady=5)
        
        def delete_user():
            response = askyesno(title="Подтверждение удаления", message=f"Вы уверены, что хотите удалить пользователя {values[0]}?")
            if response:
                user = Users.get(Users.username == values[1])
                user.delete_instance()
                tree.delete(item)
                new_window.destroy()
        button_edit = Button(new_window, text="Изменить", command=edit_user, width=15)
        button_edit.pack(pady=10)
        button_delete = Button(new_window, text="Удалить", command=delete_user, width=15)
        button_delete.pack(pady=10)
        button_close = Button(new_window, text="Закрыть", command=new_window.destroy, width=15)
        button_close.pack(pady=10)


def on_click_table_1(event):
    item = tree.identify_row(event.y)
    if item:
        x = event.x_root
        y = event.y_root
        
        new_window = Toplevel(root)
        new_window.title("Действия с записью")
        new_window.geometry(f"300x200+{x}+{y}")
        new_window.resizable(False, False)  
        
        values = tree.item(item, 'values')
        
        Label(new_window, text=f"Действия с записью:").pack()
        Label(new_window, text=f"Запись номер: {values[0]}").pack()

        def edit_role():
            new_window.destroy()
            
            edit_window = Toplevel(root)
            edit_window.title("Редактирование роли")
            edit_window.geometry("300x250")
            
            Label(edit_window, text="Редактирование роли").pack()
            
            Label(edit_window, text="Роль:").pack()
            entry_role = Entry(edit_window, width=30)
            entry_role.insert(0, values[1]) 
            entry_role.pack()

            
            def save_changes():
                new_role = entry_role.get()
                if new_role:
                    role = Role.get(Role.name == values[1])
                    role.name = new_role
                    role.save()
                    tree.item(item, values=(role.id,role.name))
                    edit_window.destroy()
            
            Button(edit_window, text="Сохранить", command=save_changes, width=15).pack(pady=10)
            Button(edit_window, text="Отмена", command=edit_window.destroy, width=15).pack(pady=5)
        
        def delete_role():
            response = askyesno(title="Подтверждение удаления", message=f"Вы уверены, что хотите удалить пользователя {values[0]}?")
            if response:
                role = Role.get(Role.name == values[1])
                role.delete_instance()
                tree.delete(item)
                new_window.destroy()
        button_edit = Button(new_window, text="Изменить", command=edit_role, width=15)
        button_edit.pack(pady=10)
        button_delete = Button(new_window, text="Удалить", command=delete_role, width=15)
        button_delete.pack(pady=10)
        button_close = Button(new_window, text="Закрыть", command=new_window.destroy, width=15)
        button_close.pack(pady=10)
        

def on_click_table_2(event):
    item = tree.identify_row(event.y)
    if item:
        x = event.x_root
        y = event.y_root
        
        new_window = Toplevel(root)
        new_window.title("Действия с записью")
        new_window.geometry(f"300x200+{x}+{y}")
        new_window.resizable(False, False)  
        
        values = tree.item(item, 'values')
        
        Label(new_window, text=f"Действия с записью:").pack()
        Label(new_window, text=f"Запись номер: {values[0]}").pack()

        def edit_news():
            new_window.destroy()
            
            edit_window = Toplevel(root)
            edit_window.title("Редактирование новости")
            edit_window.geometry("300x250")
            
            Label(edit_window, text="Редактирование новости").pack()
            
            Label(edit_window, text="Название:").pack()
            entry_name = Entry(edit_window, width=30)
            entry_name.insert(0, values[1]) 
            entry_name.pack()
            Label(edit_window, text="Описание:").pack()
            entry_description = Entry(edit_window, width=30)
            entry_description.insert(0, values[2]) 
            entry_description.pack()
            Label(edit_window, text="Автор:").pack()
            entry_author = Entry(edit_window, width=30)
            entry_author.insert(0, values[3]) 
            entry_author.pack()
            Label(edit_window, text="Дата:").pack()
            entry_data = Entry(edit_window, width=30)
            entry_data.insert(0, values[4]) 
            entry_data.pack()

            
            def save_changes():
                news_data = [entry_name.get(),entry_description.get(),entry_author.get(),entry_data.get()] 
                if len(news_data) == 4:
                    news = News.get(News.id == values[0])
                    news.title = news_data[0]
                    news.description = news_data[1]
                    news.author = news_data[2]
                    news.created_at = news_data[3]
                    news.save()

                    tree.item(item, values=(news.id,news.title,news.description,news.author,news.created_at))
                    edit_window.destroy()
            
            Button(edit_window, text="Сохранить", command=save_changes, width=15).pack(pady=10)
            Button(edit_window, text="Отмена", command=edit_window.destroy, width=15).pack(pady=5)
        
        def delete_news():
            response = askyesno(title="Подтверждение удаления", message=f"Вы уверены, что хотите удалить новость {values[0]}?")
            if response:
                print(values[0])
                news = News.get(News.id == values[0])
                news.delete_instance()
                tree.delete(item)
                new_window.destroy()
        button_edit = Button(new_window, text="Изменить", command=edit_news, width=15)
        button_edit.pack(pady=10)
        button_delete = Button(new_window, text="Удалить", command=delete_news, width=15)
        button_delete.pack(pady=10)
        button_close = Button(new_window, text="Закрыть", command=new_window.destroy, width=15)
        button_close.pack(pady=10)
        

def on_click_table_3(event):
    item = tree.identify_row(event.y)
    if item:
        x = event.x_root
        y = event.y_root
        
        new_window = Toplevel(root)
        new_window.title("Действия с записью")
        new_window.geometry(f"300x200+{x}+{y}")
        new_window.resizable(False, False)  
        
        values = tree.item(item, 'values')
        
        Label(new_window, text=f"Действия с записью:").pack()
        Label(new_window, text=f"Запись номер: {values[0]}").pack()

        def edit_news():
            new_window.destroy()
            
            edit_window = Toplevel(root)
            edit_window.title("Редактирование комментария")
            edit_window.geometry("300x250")
            
            Label(edit_window, text="Редактирование комментария").pack()
            
            Label(edit_window, text="Название:").pack()
            entry_ = Entry(edit_window, width=30)
            entry_name.insert(0, values[1]) 
            entry_name.pack()
            Label(edit_window, text="Описание:").pack()
            entry_description = Entry(edit_window, width=30)
            entry_description.insert(0, values[2]) 
            entry_description.pack()
            Label(edit_window, text="Автор:").pack()
            entry_author = Entry(edit_window, width=30)
            entry_author.insert(0, values[3]) 
            entry_author.pack()
            Label(edit_window, text="Дата:").pack()
            entry_data = Entry(edit_window, width=30)
            entry_data.insert(0, values[4]) 
            entry_data.pack()

            
            def save_changes():
                news_data = [entry_name.get(),entry_description.get(),entry_author.get(),entry_data.get()] 
                if len(news_data) == 4:
                    news = News.get(News.id == values[0])
                    news.title = news_data[0]
                    news.description = news_data[1]
                    news.author = news_data[2]
                    news.created_at = news_data[3]
                    news.save()

                    tree.item(item, values=(news.id,news.title,news.description,news.author,news.created_at))
                    edit_window.destroy()
            
            Button(edit_window, text="Сохранить", command=save_changes, width=15).pack(pady=10)
            Button(edit_window, text="Отмена", command=edit_window.destroy, width=15).pack(pady=5)
        
        def delete_news():
            response = askyesno(title="Подтверждение удаления", message=f"Вы уверены, что хотите удалить новость {values[0]}?")
            if response:
                print(values[0])
                news = News.get(News.id == values[0])
                news.delete_instance()
                tree.delete(item)
                new_window.destroy()
        button_edit = Button(new_window, text="Изменить", command=edit_news, width=15)
        button_edit.pack(pady=10)
        button_delete = Button(new_window, text="Удалить", command=delete_news, width=15)
        button_delete.pack(pady=10)
        button_close = Button(new_window, text="Закрыть", command=new_window.destroy, width=15)
        button_close.pack(pady=10)

notebook.bind("<<NotebookTabChanged>>",switch_table)

root.mainloop()