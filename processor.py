import time

def process_line(line):
    # Example: count characters in each line
    return len(line.strip())

def sequential_process(filename):
    results = []
    start = time.time()
    with open(filename, "r") as f:
        for line in f:
            results.append(process_line(line))
    end = time.time()
    print("Sequential processing time:", end - start, "seconds")
    return results

if __name__ == "__main__":
    sequential_process("sample_data.txt")
