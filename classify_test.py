from utils.classifier import classify

if __name__ == "__main__":
    inp = input("Enter:")
    result = classify(inp)
    print(result)