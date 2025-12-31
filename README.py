# A.-Draw-a-Square
for _ in range(int(input())):
	L,R,D,U = map(int,input().split())
	if L == R == D == U:
		print('YES')
	else:
		print('NO')
