#program to create lifelines
import numpy as np
from Database import df
import matplotlib.pyplot as plt
import random

LifeLines = ["Audience Poll" , "50:50"]
df = df.astype({"options" : str})

def AudiencePoll(num : int):
    List = df.options[num].split("//")
    for i in range(4):
        if List[i].lower().strip() == df.answer[num].lower().strip():
            count = i+1
            break
    Distri =  np.random.normal(count, 1, 10000)
    for i in range(len(Distri)):
        if Distri[i] < 0:
            np.delete(Distri , i)
        if Distri[i] >= 5:
            np.delete(Distri , i)
        else:
            Distri[i] = Distri[i].round()

    L = ["1" , "2" , "3" , "4"]
    Y = []
    for i in L:
        Y.append(np.count_nonzero(Distri == int(i)))
    for i in range(len(Y)):
        Y[i] = Y[i]/len(Distri) *100
    plt.bar(L , Y)
    plt.xlabel("Option Number")
    plt.ylabel("Percentage of Votes")
    plt.title("Audience Poll")
    plt.show()


def Fifty50(num : int):
    List = df.options[num].split("//")
    Solution = 0
    for i in range(4) :
        if List[i].lower().strip() == df.answer[num].lower().strip():
            Solution = List[i]
            Option = i
    i = 0
    IndList = []
    while i <=1 :
        opt = random.randint(0,3)
        if opt == Option or opt in IndList:
            continue
        else:
            IndList.append(opt)
            i += 1

    print("New Options- ")
    for i in range(len(List)):
        if i in IndList:
            continue
        else:
            print(f"{i+1}. {List[i]}")
