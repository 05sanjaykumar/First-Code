Yeah I did this at the age of 15 actually, with no guidance, no AI back in 2019 actually.  I was able to do myself. 

import pygame
from pygame.locals import *
pygame.init()
import mutagen
from mutagen.mp3 import MP3
import os
import random
import math
from tkinter import *
from tkinter import messagebox
from pygame import mixer

root = Tk()
root.withdraw()




r=messagebox.askyesnocancel("REQUEST","Wanna open Hacker Haris program?")

if r==1:
      screen= pygame.display.set_mode((1400  ,1050), pygame.RESIZABLE)
      pygame.display.set_caption("Made By Sanjay Kumar")
      pygame.display.set_icon(pygame.image.load(r'C:\Users\Admin\Downloads\spaceship (2).png'))
      FPS=pygame.time.Clock()
      R=0
      G=0
      B=0
      R_val=0.1
      G_val=0.1
      B_val=0.1
      stick=False  

      rectangle=[]
      tup=0
      width=20
      S_width=[]
      ram=0
      store=[]
      san=1
      record=[]

      BIP=0
      y=0
      bust=1
      tip=0
      SON=0
      BUN=0


      N_song=0
      red=0
      blue=0
      green=0
      red_v=0
      blue_v=0
      green_v=0
      change_val=44
      FONT=pygame.font.Font("freesansbold.ttf",52)
      VONT=pygame.font.Font("freesansbold.ttf",32)
      
      songs=[r'C:\Users\Admin\Music\song\Katy Perry - Roar.mp3',r'C:\Users\Admin\Music\song\Katy Perry - Harleys In Hawaii (Official).mp3',
             r'C:\Users\Admin\Music\song\Imagine Dragons - Believer (Lyrics).mp3',r'C:\Users\Admin\Music\song\Katy Perry - Birthday (Lyric Video).mp3',
             r'C:\Users\Admin\Music\song\Halsey - Without Me (Lyrics).mp3',r'C:\Users\Admin\Music\song\Katy Perry - Never Really Over (Lyrics).mp3',
             r'C:\Users\Admin\Music\song\Katy Perry - Daisies (Lyric Video).mp3',r'C:\Users\Admin\Music\song\Marshmello, CHVRCHES - Here With Me (Lyrics).mp3',
             r'C:\Users\Admin\Music\song\Katy Perry - Tucked (The Smile Video Series).mp3',r'C:\Users\Admin\Music\song\Taylor Swift - Bad Blood (Lyrics).mp3',
             r'C:\Users\Admin\Music\song\Katy Perry - Chained To The Rhythm (Official) ft. Skip Marley.mp3',r'C:\Users\Admin\Music\song\Katy Perry - Teenage Dream with Lyrics.mp3',]
      song=["Roar","Harleys In Hawaii","Believer","Birthday","Without Me","Never Really Over","Daisies","Here With Me","Tucked","Bad Blood","Chained To The Rhythm","Teenage Dream","Roar"]
      vol=0
      volume=0.5
      set_=False
      def rec(san):
            global record
            record.append(san)
      def draw():
            global width,rectangle,store,ram,S_width,san,y,record,set_,R,G,B,R_val,G_val,B_val,change_val
            
            for x in range(change_val):
                  
                  pygame.draw.rect(screen,(math.floor(R),math.floor(G),math.floor(B)),(S_width[x],700,20,store[x]))
                  if  store[x]<=-39:
                        san=random.randint(1,3)
                        if set_==True:
                              record[x]=san
                        
                  if store[x]>=-1:
                        san=-(random.randint(1,3))
                        if set_==True:
                              record[x]=san
                  
                  if y<change_val:
                        
                        rec(san)
                  if y==change_val-1:
                        set_=True
                  y+=1
                  store[x]+=record[x]
                  if R>=254:
                        R_val=-0.1
                  if G>=253:
                        G_val=-0.2
                  if B>=252:
                        B_val=-0.3
                  if R<=3:
                        R_val=0.1
                  if G<=3:
                        G_val=0.2
                  if B<=3:
                        B_val=0.3
                  R+=R_val
                  G+=G_val
                  B+=B_val

      def volume_type(vol):
            
            pygame.mixer_music.set_volume(vol)
            return
      def load_music():
            global bust,songs,tip,BUN,BIP,R,G,B
            
            if bust==0:
                  tip+=1
                  BUN=0
                  music()
                  
            if BIP==1:
                  BUN=0
                  BIP=0
            if tip ==12:
                  tip=0
            if tip==-1:
                  tip=11
            #alpha= pygame.screen((1400,1050), pygame.SRCALPHA)
            show=FONT.render(song[tip],True,(R,G,B))
            text_rect = show.get_rect(center=(1400//2, 1050//2))
            screen.blit(show, text_rect)
            #print(tip)
            
            
      def music():
            global tip,BUN
            pygame.mixer_music.load(songs[tip])
            pygame.mixer_music.play(1,BUN)
            #print(BUN)
            #pygame.mixer_music.queue(r'C:\Users\Admin\Music\song\Katy Perry - Harleys In Hawaii (Official).mp3')
           
                  
                  
                 
      for x in range(change_val):
            ram=random.randint(0,40)
            tup=(width,550,20,-ram)
            rectangle.append(tup)
            store.append(-ram)
            width+=30
            S_width.append(width)
      run = True
      while run:

            if red>=254:
                        red_v=-0.01
            if green>=253:
                  green_v=-0.02
            if blue>=252:
                  blue_v=-0.03
            if red<=3:
                  red_v=0.01
            if green<=3:
                  green_v=0.02
            if blue<=3:
                  blue_v=0.03
            red+=red_v
            green+=green_v
            blue+=blue_v
            screen.fill((math.floor(red),math.floor(green),math.floor(blue)))
            #screen.fill((0,0,0))             
            for event in pygame.event.get():
                  if event.type == pygame.QUIT:
                        run = False
                        os._exit(0)
                  if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                              stick=True
                              music()
                        if event.key == pygame.K_UP:
                              vol=0.01
                              volume_type(vol)
                        if event.key==pygame.K_DOWN:
                              vol=-0.01
                              volume_type(vol)
                        if event.key==pygame.K_RIGHT:
                              SON=10
                              
                              BUN+=SON+ono//1000
                              music()
                        if event.key==pygame.K_LEFT:
                              SON=-10+ono//1000
                              
                              if  BUN<0:
                                    BUN=0
                              BUN+=SON
                              music()
                        if event.key==pygame.K_a:
                              tip-=1
                              
                              BIP=1
                              load_music()
                              music()
                        if event.key==pygame.K_d:
                              tip+=1
                              
                              BIP=1
                              load_music()
                              music()
                        if event.key==pygame.K_p:
                              if stick==False:
                                    stick=True
                              if stick==True:
                                    stick=False
                  if event.type == pygame.KEYUP:
                        if event.key == pygame.K_UP:
                              vol=0
                              
                        if event.key==pygame.K_DOWN:
                              vol=0
                  if event.type == pygame.MOUSEBUTTONUP:
                        stick=True
                        music()
                  
            star=random.randint(50,150)
            if stick==True:
                  bust=pygame.mixer_music.get_busy()
                  
                  load_music()
                  draw()
            volume+=vol
            if volume>1:
                  volume=1
            if volume<0:
                  volume=0
            volume_type(volume)
            if tip+1==12:
                  N_song=song[0]
            if tip+1==-1:
                  N_song=song[11]
            N_song=song[tip+1]
            mx,my=pygame.mouse.get_pos()
            SOE=VONT.render("Volume: "+str(int(volume*100))+"%",True,(255,255,255))
            MOE=VONT.render("Next song: "+str(N_song),True,(255,255,255))
           
            screen.blit(SOE,(1150,50))
            screen.blit(MOE,(50,50))
            ono=pygame.mixer.music.get_pos()
            audio = MP3(songs[tip])
            audio_info = audio.info    
            s = str(audio_info.length)
            time_ran=ono//1000
            PONE=str(time_ran+BUN)
            POE=VONT.render("time_run : "+PONE[0]+PONE[1:],True,(255,255,255))
            KOE=VONT.render("Total length: "+s[0]+":"+s[1:3],True,(255,255,255))
            screen.blit(KOE,(50,150))
            screen.blit(POE,(1150,150))
            pygame.display.update()
            FPS.tick(star)

else:
      os._exit(0)
