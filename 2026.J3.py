import sys
def solve():
    input_data=sys.stdin.read().split()
    if not input_data:
        return
    ngoc_line=input_data[0]
    minh_line=input_data[1]
    i=0
    j=0
    ngoc_eat=0
    minh_eat=0
    wins_against={'R':'G','G':'B','B':'R'}
    while i<len(ngoc_line) and j<len(minh_line):
        ngoc_candy=ngoc_line[i]
        minh_candy=minh_line[j]
        if ngoc_candy==minh_candy:
            ngoc_eat +=1
            minh_eat +=1
            i +=1
            j +=1
        elif wins_against[ngoc_candy]==minh_candy:
            ngoc_eat +=1
            j +=1
        else:
            minh_eat +=1
            i +=1
    if i<len(ngoc_line):
        ngoc_eat +=len(ngoc_line)-i
    if j<len(minh_line):
        minh_eat +=len(minh_line)-j
    print(ngoc_eat)
    print(minh_eat)
if __name__=='__main__':
    solve()