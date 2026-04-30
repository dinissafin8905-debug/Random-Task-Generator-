import json, random, os
from tkinter import *
from tkinter import ttk, messagebox

class TG:
    def __init__(self, r):
        self.r = r
        self.r.title("Генератор задач")
        self.r.geometry("850x600")
        
        # Задачи (название, тип)
        self.t = [
            {"n": "Прочитать статью", "tp": "учёба"},
            {"n": "Сделать зарядку", "tp": "спорт"},
            {"n": "Сделать уроки", "tp": "учёба"},
            {"n": "Пробежать 2 км", "tp": "спорт"},
            {"n": "Помыть посуду", "tp": "работа"},
            {"n": "Выучить слова", "tp": "учёба"},
            {"n": "Отжаться 30 раз", "tp": "спорт"},
            {"n": "Убрать в комнате", "tp": "работа"},
            {"n": "Посмотреть урок", "tp": "учёба"},
            {"n": "Помочь родителям", "tp": "работа"},
        ]
        
        self.h = []  # история
        self.f = "tasks.json"  # файл
        
        self.load()
        self.ui()
        self.upd()
    
    def ui(self):
        # Верхняя рамка
        f1 = LabelFrame(self.r, text="Генератор", padx=10, pady=10)
        f1.pack(pady=10, padx=10, fill="x")
        
        self.l = Label(f1, text="Нажми кнопку!", wraplength=750, font=("Arial", 14, "bold"), fg="green")
        self.l.pack(pady=15)
        
        self.b1 = Button(f1, text="СГЕНЕРИРОВАТЬ", command=self.gen, bg="green", fg="white", font=("Arial", 12, "bold"))
        self.b1.pack(pady=10)
        
        # Средняя рамка
        f2 = LabelFrame(self.r, text="Добавить задачу", padx=10, pady=10)
        f2.pack(pady=5, padx=10, fill="x")
        
        Label(f2, text="Название:").grid(row=0, column=0, padx=5, pady=5)
        self.e1 = Entry(f2, width=50)
        self.e1.grid(row=0, column=1, padx=5, pady=5)
        
        Label(f2, text="Тип:").grid(row=1, column=0, padx=5, pady=5)
        self.cb = ttk.Combobox(f2, values=["учёба", "спорт", "работа"], width=20)
        self.cb.grid(row=1, column=1, padx=5, pady=5, sticky="w")
        
        self.b2 = Button(f2, text="ДОБАВИТЬ", command=self.add, bg="orange", fg="white")
        self.b2.grid(row=2, column=0, columnspan=2, pady=10)
        
        # Нижняя часть (фильтры + история)
        f3 = Frame(self.r)
        f3.pack(pady=5, padx=10, fill="both", expand=True)
        
        # Фильтры слева
        f4 = LabelFrame(f3, text="Фильтр", padx=10, pady=10)
        f4.pack(side=LEFT, fill="both", expand=False, padx=(0,5))
        
        self.fv = StringVar()
        self.fv.set("все")
        
        Radiobutton(f4, text="Все", variable=self.fv, value="все", command=self.upd).pack(anchor="w", pady=3)
        Radiobutton(f4, text="Учёба", variable=self.fv, value="учёба", command=self.upd).pack(anchor="w", pady=3)
        Radiobutton(f4, text="Спорт", variable=self.fv, value="спорт", command=self.upd).pack(anchor="w", pady=3)
        Radiobutton(f4, text="Работа", variable=self.fv, value="работа", command=self.upd).pack(anchor="w", pady=3)
        
        Button(f4, text="Сбросить", command=self.clr_f, bg="gray", fg="white").pack(pady=10, fill="x")
        
        self.st = Label(f4, text="", fg="blue")
        self.st.pack(pady=5)
        
        # История справа
        f5 = LabelFrame(f3, text="История", padx=10, pady=10)
        f5.pack(side=RIGHT, fill="both", expand=True)
        
        # Таблица
        self.tbl = ttk.Treeview(f5, columns=("n", "tp"), show="headings")
        self.tbl.heading("n", text="Задача")
        self.tbl.heading("tp", text="Тип")
        self.tbl.column("n", width=400)
        self.tbl.column("tp", width=100)
        self.tbl.pack(fill="both", expand=True)
        
        # Кнопки
        f6 = Frame(f5)
        f6.pack(fill="x", pady=10)
        
        Button(f6, text="Очистить всё", command=self.clr_h, bg="red", fg="white").pack(side=LEFT, padx=5)
        Button(f6, text="Удалить", command=self.del_sel, bg="orange", fg="white").pack(side=LEFT, padx=5)
        Button(f6, text="Список задач", command=self.show_all, bg="blue", fg="white").pack(side=RIGHT, padx=5)
    
    def gen(self):
        if len(self.t) == 0:
            messagebox.showerror("Ошибка", "Нет задач!")
            return
        n = random.randint(0, len(self.t)-1)
        task = self.t[n]
        self.l.config(text=f"✨ {task['n']} ✨")
        self.h.append(task.copy())
        self.save()
        self.upd()
        messagebox.showinfo("Успех", f"Задача: {task['n']}")
    
    def add(self):
        n = self.e1.get().strip()
        tp = self.cb.get().strip().lower()
        
        # Проверки
        if n == "":
            messagebox.showerror("Ошибка", "Введите название!")
            return
        if len(n) < 3:
            messagebox.showerror("Ошибка", "Минимум 3 символа!")
            return
        if tp == "":
            messagebox.showerror("Ошибка", "Выберите тип!")
            return
        if tp not in ["учёба", "спорт", "работа"]:
            messagebox.showerror("Ошибка", "Тип: учёба, спорт или работа")
            return
        
        # Проверка на дубликат
        for task in self.t:
            if task["n"].lower() == n.lower() and task["tp"] == tp:
                messagebox.showwarning("Внимание", "Такая задача уже есть!")
                return
        
        self.t.append({"n": n, "tp": tp})
        self.e1.delete(0, END)
        self.cb.set("")
        messagebox.showinfo("Успех", f"Добавлено! Всего: {len(self.t)}")
    
    def upd(self):
        # Очищаем таблицу
        for i in self.tbl.get_children():
            self.tbl.delete(i)
        
        # Фильтруем
        flt = self.fv.get()
        flt_h = []
        for task in self.h:
            if flt == "все" or task["tp"] == flt:
                flt_h.append(task)
        
        # Заполняем
        for task in flt_h:
            self.tbl.insert("", END, values=(task["n"], task["tp"]))
        
        # Статистика
        self.st.config(text=f"Всего: {len(self.h)} | Показано: {len(flt_h)}")
    
    def clr_f(self):
        self.fv.set("все")
        self.upd()
    
    def clr_h(self):
        if len(self.h) == 0:
            messagebox.showinfo("Инфо", "История пуста")
            return
        if messagebox.askyesno("Подтверждение", f"Очистить {len(self.h)} задач?"):
            self.h = []
            self.save()
            self.upd()
            messagebox.showinfo("Успех", "История очищена!")
    
    def del_sel(self):
        sel = self.tbl.selection()
        if not sel:
            messagebox.showwarning("Внимание", "Выберите задачу!")
            return
        
        for item in sel:
            val = self.tbl.item(item, "values")
            name = val[0]
            tp = val[1]
            for i in range(len(self.h)):
                if self.h[i]["n"] == name and self.h[i]["tp"] == tp:
                    self.h.pop(i)
                    break
        
        self.save()
        self.upd()
        messagebox.showinfo("Успех", "Задача удалена!")
    
    def show_all(self):
        if len(self.t) == 0:
            messagebox.showinfo("Библиотека", "Задач нет")
            return
        
        txt = "ВСЕ ЗАДАЧИ:\n\n"
        for tp in ["учёба", "спорт", "работа"]:
            em = "📚" if tp == "учёба" else ("⚽" if tp == "спорт" else "🏠")
            txt += f"{em} {tp}:\n"
            for task in self.t:
                if task["tp"] == tp:
                    txt += f"   • {task['n']}\n"
            txt += "\n"
        
        messagebox.showinfo("Библиотека", txt)
    
    def load(self):
        if os.path.exists(self.f):
            try:
                f = open(self.f, "r", encoding="utf-8")
                self.h = json.load(f)
                f.close()
            except:
                self.h = []
    
    def save(self):
        f = open(self.f, "w", encoding="utf-8")
        json.dump(self.h, f, ensure_ascii=False, indent=4)
        f.close()

# Запуск
r = Tk()
app = TG(r)
r.mainloop()
