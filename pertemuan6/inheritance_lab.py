class Employee:
    def __init__(self, name, salary):
        print(f"[Employee] Menginisialisasi {name}")
        self.name = name
        self.salary = salary

    def work(self):
        print(f"{self.name} sedang bekerja secara umum.")

    def __str__(self):
        return f"{self.name} (gaji: {self.salary})"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        print(f"[Manager] Menginisialisasi {name}")
        super().__init__(name, salary)
        self.team_size = team_size

    def work(self):
        print(f"{self.name} sedang mengatur rapat dan memantau tim berjumlah {self.team_size} orang.")

    def manage(self):
        print(f"{self.name} sedang melakukan manajemen tim.")


class Engineer(Employee):
    def __init__(self, name, salary, programming_lang):
        print(f"[Engineer] Menginisialisasi {name}")
        super().__init__(name, salary)
        self.programming_lang = programming_lang

    def work(self):
        print(f"{self.name} sedang menulis kode dalam bahasa {self.programming_lang}.")

    def code(self):
        print(f"{self.name} sedang melakukan debugging kode.")


class TechLead(Manager, Engineer):
    def __init__(self, name, salary, team_size, programming_lang, project_name):
        print(f"[TechLead] Menginisialisasi {name}")
        super().__init__(name=name, salary=salary, team_size=team_size, programming_lang=programming_lang)
        self.project_name = project_name

    def work(self):
        print(f"\n--- Sebagai TechLead ---")
        super().work()
        Engineer.work(self)
        print(f"{self.name} juga memimpin proyek {self.project_name}.")

    def lead_meeting(self):
        print(f"{self.name} memimpin daily stand-up untuk proyek {self.project_name}.")


if __name__ == "__main__":
    techlead = TechLead(
        name="Andi Wijaya",
        salary=25000000,
        team_size=5,
        programming_lang="Python",
        project_name="AI Platform"
    )

    print(techlead)
    print(f"Team size: {techlead.team_size}")
    print(f"Programming language: {techlead.programming_lang}")
    print(f"Project: {techlead.project_name}")

    techlead.work()

    techlead.manage()
    techlead.code()
    techlead.lead_meeting()

    print(TechLead.__mro__)
