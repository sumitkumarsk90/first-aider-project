import time

def main():
    start_time = time.time()
    print("Hello Aider")
    end_time = time.time()
    execution_time = end_time - start_time
    print(f"Execution time logged: {execution_time:.4f} seconds")

if __name__ == "__main__":
    main()
