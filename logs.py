from datetime import datetime 

class Logs:
    def __init__(self):
        self.objects = []

    def add_log(self, opperation="unknowe", product="unknowe"):
        self.objects.append({
            "opperation": opperation,
            "opperation of": product,
            "time": datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        })

    def show_logs(self):
        return self.objects

