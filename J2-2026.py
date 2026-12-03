scores=[]
for _ in range(5):
    score=int(input())
    scores.append(score)
scores.sort()
D=int(input())
total_score=sum(scores[1:4])*D
print(total_score)