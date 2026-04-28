import os
import csv
import json


class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print("File found: students.csv")
            return True
        else:
            print("Error: students.csv not found.")
            return False

    def create_output_folder(self):
        print("Checking output folder...")
        if os.path.exists("output"):
            print("Output folder already exists: output/")
        else:
            os.makedirs("output")
            print("Output folder created: output/")


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            f = open(self.filename, encoding="utf-8")
            reader = csv.DictReader(f)
            for row in reader:
                self.students.append(row)
            f.close()
            print("Data loaded successfully:", len(self.students), "students")
        except FileNotFoundError:
            print("Error: File not found.")
        return self.students

    def preview(self, n=5):
        print("First 5 rows:")
        print("-" * 30)
        for i in range(n):
            s = self.students[i]
            print(s["student_id"], "|", s["age"], "|", s["gender"], "|", s["country"], "| GPA:", s["GPA"])
        print("-" * 30)


class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):

        print("-" * 30)
        print("Lambda / Map / Filter")
        print("-" * 30)
        top_scorers = list(filter(lambda s: float(s["final_exam_score"]) > 95, self.students))
        print("final_exam_score > 95 :", len(top_scorers))
        gpa_values = list(map(lambda s: float(s["GPA"]), self.students))
        print("GPA values (first 5) :", gpa_values[:5])
        good_assignments = list(filter(lambda s: float(s["assignment_score"]) > 90, self.students))
        print("assignment_score > 90 :", len(good_assignments))
        print("-" * 30)


        sorted_students = sorted(self.students, key=lambda s: float(s["final_exam_score"]), reverse=True)
        top10 = sorted_students[:10]

        top10_list = []
        for i in range(10):
            s = top10[i]
            try:
                top10_list.append({
                    "rank": i + 1,
                    "student_id": s["student_id"],
                    "country": s["country"],
                    "major": s["major"],
                    "final_exam_score": float(s["final_exam_score"]),
                    "GPA": float(s["GPA"])
                })
            except ValueError:
                print("Warning: skipping student", s["student_id"])

        self.result = {
            "analysis": "Top 10 Students by Exam Score",
            "total_students": len(self.students),
            "top_10": top10_list
        }
        return self.result

    def print_results(self):
        print("-" * 30)
        print("Top 10 Students by Exam Score")
        print("-" * 30)
        for s in self.result["top_10"]:
            print(str(s["rank"]) + ".", s["student_id"], "|", s["country"], "|", s["major"], "| Score:", s["final_exam_score"], "| GPA:", s["GPA"])
        print("-" * 30)
        print("=" * 30)
        print("ANALYSIS RESULT")
        print("=" * 30)
        print("Analysis       :", self.result["analysis"])
        print("Total students :", self.result["total_students"])
        print("Top 10 saved to output/result.json")
        print("=" * 30)


class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            f = open(self.output_path, "w", encoding="utf-8")
            json.dump(self.result, f, indent=4)
            f.close()
            print("Result saved to", self.output_path)
        except Exception as e:
            print("Error:", e)


# MAIN
fm = FileManager("students.csv")
if fm.check_file() == False:
    print("Stopping program.")
    exit()
fm.create_output_folder()

dl = DataLoader("students.csv")
dl.load()
dl.preview()

analyser = DataAnalyser(dl.students)
analyser.analyse()
analyser.print_results()

saver = ResultSaver(analyser.result, "output/result.json")
saver.save_json()

# test error
dl2 = DataLoader("wrong_file.csv")
dl2.load()