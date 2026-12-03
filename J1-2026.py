B=int(input())
T=int(input())
P=int(input())
remaining=T-P
if remaining>=B:
    left_after_besa=remaining-B
    print(f"Y {left_after_besa}")
else:
    print("N")