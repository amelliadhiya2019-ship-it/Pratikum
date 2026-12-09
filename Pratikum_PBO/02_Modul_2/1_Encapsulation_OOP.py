class Student:
    def __init__(self, sid, name, gpa=0.0):
        self.sid = sid          
        self.name = name        
        self._credits = 0       
        self.__gpa = gpa        

    def get_gpa(self):
        return self.__gpa

    def set_gpa(self, value):
        if not (0.0 <= value <= 4.0):
            raise ValueError("GPA harus antara 0.0 dan 4.0")
        self.__gpa = round(value, 2)

    def add_credits(self, n):
        if n < 0:
            raise ValueError("credits tidak boleh negatif")
        self._credits += n

    def classify(self):
        if self.__gpa >= 3.5:
            return "Cum Laude"
        elif self.__gpa >= 2.5:
            return "Good"
        else:
            return "Remedial"


if __name__ == "__main__":
    students = [
        Student("S100", "Ana", 3.1),
        Student("S101", "Budi", 2.2),
        Student("S102", "Citra", 3.85),
        Student("S103", "Deni", 2.75),]

    
    students[0].set_gpa(3.75)
    students[0].add_credits(3)

    for mhs in students:
        status = mhs.classify()
        ket_cumlaude = "Cum Laude" if status == "Cum Laude" else f"Tidak Cum Laude ({status})"
        print(f"{mhs.name} | GPA: {mhs.get_gpa()} | {ket_cumlaude} | Credits: {mhs._credits}")