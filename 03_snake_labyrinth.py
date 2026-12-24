"""SNAKE LABYRINTH — eat apples and avoid walls/self. Arrows; R restart."""
import random, pygame
pygame.init(); CELL=24; COLS,ROWS=25,22; W,H=COLS*CELL,ROWS*CELL
s=pygame.display.set_mode((W,H)); pygame.display.set_caption("Snake Labyrinth")
clock=pygame.time.Clock(); f=pygame.font.SysFont(None,28)
def reset():
 snake=[(COLS//2,ROWS//2),(COLS//2-1,ROWS//2),(COLS//2-2,ROWS//2)]
 return snake,(1,0), (random.randrange(COLS),random.randrange(ROWS)),0,False
snake,d,apple,score,over=reset(); acc=0; run=True
while run:
 dt=clock.tick(60)/1000; acc+=dt
 for e in pygame.event.get():
  if e.type==pygame.QUIT: run=False
  if e.type==pygame.KEYDOWN:
   if e.key==pygame.K_ESCAPE: run=False
   if e.key==pygame.K_r: snake,d,apple,score,over=reset(); acc=0
   nd={pygame.K_UP:(0,-1),pygame.K_DOWN:(0,1),pygame.K_LEFT:(-1,0),pygame.K_RIGHT:(1,0)}.get(e.key)
   if nd and nd!=( -d[0],-d[1]): d=nd
 if not over and acc>.12:
  acc=0; head=(snake[0][0]+d[0],snake[0][1]+d[1])
  if head[0]<0 or head[0]>=COLS or head[1]<0 or head[1]>=ROWS or head in snake: over=True
  else:
   snake.insert(0,head)
   if head==apple:
    score+=1
    while True:
     apple=(random.randrange(COLS),random.randrange(ROWS))
     if apple not in snake: break
   else: snake.pop()
 s.fill((12,24,25))
 for x,y in snake: pygame.draw.rect(s,(60,220,145),(x*CELL+2,y*CELL+2,CELL-4,CELL-4),border_radius=5)
 pygame.draw.circle(s,(255,90,90),(apple[0]*CELL+CELL//2,apple[1]*CELL+CELL//2),CELL//3)
 s.blit(f.render(f"Apples: {score}",True,"white"),(8,8))
 if over: s.blit(f.render("Game over — press R",True,(255,220,100)),(W//2-105,H//2))
 pygame.display.flip()
pygame.quit()
