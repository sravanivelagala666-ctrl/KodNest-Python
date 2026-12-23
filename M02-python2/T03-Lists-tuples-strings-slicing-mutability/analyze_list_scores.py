n = int(input())
scores = []
for i in range(n):
    scores.append(int(input()))
search_score = int(input())
print(f"Highest Score: {max(scores)}")
print(f"Lowest Score: {min(scores)}")
print(f"Total Score: {sum(scores)}")

if search_score in scores:
    print("Search Result: Found")
else:
    print("search Result: Not Found")
    