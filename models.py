from database import get_connection

class Task:
    def __init__(self, id, title, description, done):
        self.id = id
        self.title = title
        self.description = description
        self.done = done

    @staticmethod
    def create(title, description=""):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (title, description) VALUES (?, ?)", (title, description))
        conn.commit()
        conn.close()

    @staticmethod
    def all():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, description, done FROM tasks")
        rows = cursor.fetchall()
        conn.close()
        return [Task(*row) for row in rows]

    @staticmethod
    def update(task_id, done):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET done=? WHERE id=?", (done, task_id))
        conn.commit()
        conn.close()

    @staticmethod
    def delete(task_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
        conn.commit()
        conn.close()
