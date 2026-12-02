#! /usr/bin/python3 
#Vamos a hacer un cuadro de texto enorme, que se imprima mientras que el usuario no muera.
import sys
import time
from pynput import keyboard
import os
w=False
a=False
s=False
d=False
f=False
GameOver=False
shot=False
Select=False
class screen:
    def __init__(self, n):
        self.n = n

    def Screen(self, x, y, disparos, k2, VAR):
        if disparos is None:
            disparos=[]
        Rows = 32
        Cols = 32
        for i in range(Rows):
            for j in range(Cols):
                # Borde izquierdo
                if j == 0:
                    print("|", end=" ")
                # Borde derecho (con salto de línea)
                elif j == 31:
                    print("|")
                # Jugador
                elif j == x and i == y:
                    print(f"{VAR}", end=" ")
                # Disparo (coordenada k)
                elif disparos and (i,j) in disparos:
                    print("º", end=" ")
                # Espacio vacío
                else:
                    print(" ", end=" ")


        return x,y 
    
def on_press(key):
 global w,a,s,d,GameOver,shot,Select,f
 try:
    if key.char=='w':
        w=True
    if key.char=='a':
        a=True
    if key.char=='s':
        s=True
    if key.char=='d':
        d=True
    if key.char=='f':
        f=True
    if key.char=='q':
        Select=True
        GameOver=True
        return False
 except AttributeError:
     pass
def on_release(key):
    pass


def Game(n,m):
    x=n
    y=m
    GameOver=bool
    if x==1 or x==31:
        GameOver= True
    elif y==1 or y==31:
        GameOver= True
    else:
        GameOver=False
    
def Main(AVATAR):
    global w,a,s,d,GameOver,shot,f
    n=16 
    m=16
    disparos=[]
    game_screen=screen(1)
    Listener=keyboard.Listener(on_press=on_press,on_release=on_release)
    Listener.start()
    while not GameOver:
        os.system('clear')
        nuevos_disparos=[]
        for bf,bc in disparos:
            nueva_fila=bf-1
            if nueva_fila>=0:
                nuevos_disparos.append((nueva_fila,bc))
        disparos=nuevos_disparos
        if w:
           m=m-1
           w=False
        if a:
           n=n-1
           a=False
        if s:
           m=m+1
           s=False
        if d:
           n=n+1
           d=False
         
        if n<1:
           n=1
        if n>30:
           n=30
        if m<0:
           m=0
        if m>31:
           m=31
              
        if f:
         shot=True
         disparos.append((m-1,n))
         f=False
        n,m=game_screen.Screen(n,m,disparos,None,AVATAR)
        time.sleep(0.09)
    else:
        os.system('clear')
        game_screen.Screen(16,16,0,0,"GAME OVER")
        Listener.stop()
def ChoosePersonaje():
    global w,s,Shot,a,d,Select,GameOver
    Listener1=keyboard.Listener(on_press=on_press,on_release=on_release)
    Listener1.start()
    Personaje_Screen=screen(1)
    Personajes=['A','B','X','C','8','T','!','?',':3',':x:','QW']
    i=int()
    while not Select:
        if a:
            i=i-1
            a=False
        if d:
            i=i+1
            d=False
        if i<=0: i=0
        if i>(len(Personajes)-1): i=len(Personajes)-1
        Personaje_Screen.Screen(16,16,None,None,Personajes[i])
        
        time.sleep(0.1)
        os.system('clear')
        
    else:
        Personajes[i]
        Listener1.stop()
        os.system('clear')
        Personaje_Screen.Screen(16,16,None,None,"Beginning...")
        time.sleep(2)
        return Personajes[i]
if __name__=="__main__":
    Personaje=ChoosePersonaje()
    GameOver=False
    Main(AVATAR=Personaje)

    input()
