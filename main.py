import tkinter as tk
from tkinter.ttk import *
from tkinter.font import *
import os
import random
import time

def tx_get():#励志语录
    #print('Extracting inspirational quotes...')
    with open('txn/tx.txt', 'r', encoding='utf-8')as f:
        data1 = f.read()
    dt1=data1.split('\n')
    #print(dt)
    t=random.choice(dt1)
    #print('Extract inspirational quotes finished')
    return '\n'+t

def motx_get():#宜忌抽取
    #print('Extracting auspicious and taboo items...')
    with open('txn/motx.txt', 'r', encoding='utf-8')as f:
        data2=f.read()
    dt2=data2.split('\n')
    for i in range(len(dt2)):
        dt2[i]=dt2[i].split(',')
    #print('Extracting auspicious and taboo items finished')
    return [random.sample(dt2[0], 2), random.sample(dt2[1], 2)]

def get_image(rpath):#计算图片数
    piclist=[]
    #print('Counting pictures...')
    img_suffix=['.png']
    for dipath,na,fn in os.walk(rpath):
        for i in fn:
            ext=os.path.splitext(i)[1].lower()
            if ext in img_suffix:
                di=os.path.join(dipath,i)
                piclist.append(di)
    #print('Count pictures finished')
    #print(piclist)
    return piclist

def img_sure(rpath,gipath):
    #print('Ensuring path...')
    for dipath, na, fn in os.walk(rpath):
        for i in fn:
            di = os.path.join(dipath, i)
            if di==gipath:
                #print("Path ensured")
                return True
    return False

def outshow(wo,x,y,n=2):
    if n==1:
        tfc=tf1
    else:
        tfc=tf2
    f1.create_text(x-1, y-1, text=wo, font=tfc, fill='black')
    f1.create_text(x+1, y-1, text=wo, font=tfc, fill='black')
    f1.create_text(x-1, y+1, text=wo, font=tfc, fill='black')
    f1.create_text(x+1, y+1, text=wo, font=tfc, fill='black')
    f1.create_text(x, y, text=wo, font=tfc, fill='white')


if __name__=='__main__':
    today=time.strftime('%Y%m%d',time.localtime())
    with open('txn/save.txt','r',encoding='utf-8')as f:
        data3=f.read()
    data3=data3.split(' ')
    #print('Read save finished')
    if data3[0]==today:
        n=data3[1]
        motx=data3[2]+' '+data3[3]+' '+data3[4]+' '+data3[5]
        tx2=data3[7]
        tx=data3[8]
    else:
        #随机
        n=str(random.choice(get_image('bg')))
        tx =random.choice(['大吉','中吉','小吉'])
        #print(tx)
        l=motx_get()
        #print(l)
        tx2=tx_get()
        #文字内容
        motx=''
        for i in l:
            for j in i:
                motx+=['宜','忌'][l.index(i)]+j+' '
            motx+='\n'
        #print(motx)

        t=today+' '+n+' '+motx+' '+tx2+' '+tx
        print(t)
        #print('Random choose finished')
        with open('txn/save.txt','w',encoding='utf-8')as f:
            f.write(t)
        #print('Save finished')

    #背景图片
    bg=n
    if not(img_sure("bg",n)):
        print("WARNING!!:The path was lost:"+n)
        bg="bg/im3.png"
    #窗口生成
    w = Tk()
    w.title('chouqian')
    #w.iconbitmap('1.ico')
    f1 = Canvas(w, width=350, height=498)
    im=PhotoImage(file=bg)
    f1.create_image(0, 0, image=im, anchor='nw')


    tf1 = Font(family='微软雅黑', size=20, weight=BOLD)
    tf2 = Font(family='微软雅黑', size=15, weight=BOLD)


    outshow(today+'运势：',175,100,1)
    outshow(tx,175,140,1)
    outshow(motx,175,200)

    txfin='\n'.join([tx2[i:i+15]for i in range(0,len(tx2),15)])
    outshow(txfin, 175, 240+len(tx2)//15*20)

    #print('Window randering suceeded')
    f1.pack()

    f1.mainloop()
