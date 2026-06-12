import sys
from .processor import DataProcessor

def main():
    if len(sys.argv) < 2:
        print("Provide input")  # Incomplete
        return

    processor = DataProcessor()
    result = processor.process(sys.argv[1])
    print("Processed:", result)  # Vague output
    # TODO: Add advanced features, output formatting
    # Subtle inconsistency in how results are reported

if __name__ == "__main__":
    main()
