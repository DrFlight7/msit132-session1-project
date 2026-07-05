import time

class DataProcessor:
    def __init__(self, filename):
        self.filename = filename
        self.results = []

    def load_and_process(self):
        start = time.time()
        with open(self.filename, "r") as f:
            for line in f:
                self.results.append(len(line.strip()))
        end = time.time()
        print(f"Processed {self.filename} in {end - start:.4f} seconds")

    def report(self):
        print("Total lines processed:", len(self.results))
        print("Average length:", sum(self.results) / len(self.results))

if __name__ == "__main__":
    dp1 = DataProcessor("sample_data.txt")
    dp1.load_and_process()
    dp1.report()
