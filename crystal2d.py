# بلورة ثنائية: شبكة 5x5، بذرة في الوسط، نمو بقاعدة محلية، واستكشاف الحالات المستقرة
import itertools
N=5
def neighbors(i,j):
 return [(i+di,j+dj) for di,dj in [(1,0),(-1,0),(0,1),(0,-1)] if 0<=i+di<N and 0<=j+dj<N]
def grow(grid):
 # خانة فارغة تنضم إن كان لها جار ممتلئ واحد على الأقل
 new=[row[:] for row in grid];changed=False
 for i in range(N):
  for j in range(N):
   if not grid[i][j] and sum(grid[x][y] for x,y in neighbors(i,j))>=1:
    new[i][j]=1;changed=True
 return new,changed
grid=[[0]*N for _ in range(N)];grid[2][2]=grid[2][3]=grid[3][2]=grid[3][3]=1
steps=0
while True:
 grid,ch=grow(grid);steps+=1
 if not ch:break
print('خطوات',steps,'ممتلئ',sum(sum(r) for r in grid),'من',N*N)
for r in grid:print(''.join('#' if c else '.' for c in r))
# عيب: خانة ممتلئة معزولة تشفى؟
grid=[[1]*N for _ in range(N)];grid[2][2]=0
grid,ch=grow(grid)
print('عيب وحيد شفي؟',grid[2][2]==1)
