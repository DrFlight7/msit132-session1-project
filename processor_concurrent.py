import time
from concurrent.futures import ThreadPoolExecutor

def process_line(line):
    return len(line.strip())

def concurrent_process(filename):
    start = time.time()
    with open(filename, "r") as f:
        lines = f.readlines()

    with ThreadPoolExecutor() as executor:
        results = list(executor.map(process_line, lines))

    end = time.time()
    print("Concurrent processing time:", end - start, "seconds")
    return results

if __name__ == "__main__":
    # Sequential baseline
    import processor
    seq_results = processor.sequential_process("sample_data.txt")

    # Concurrent run
    conc_results = concurrent_process("sample_data.txt")

    # Compare
    print("Sequential length sum:", sum(seq_results))
    print("Concurrent length sum:", sum(conc_results))
    print("Speedup factor:", len(seq_results) / len(conc_results))  # simple demo metric
