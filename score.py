import sys

def calculate_sum_and_average(scores):
    total = sum(scores)
    avg = total / len(scores)
    return total, avg

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scores.py <score1> <score2> <score3> ...")
        sys.exit(1)

    # Convert CLI args to integers
    scores = [int(value) for value in sys.argv[1:]]

    total, avg = calculate_sum_and_average(scores)

    print("Scores:", scores)
    print("Sum of scores:", total)
    print("Average of scores:", avg)


