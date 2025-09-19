from LifeLines import *
from score import *
from Database import df
import time
import random
import os
from pydub import AudioSegment
from pydub.playback import play

Solution = None


def Welcome():
    print("============================================================")
    name = str(input("Dear Contestant please enter your name: "))
    time.sleep(1)
    print("============================================================")
    print(f"Welcome to Kaun Banega Crore Pati {name}!")
    time.sleep(1)
    print("============================================================")
    print("""1. If a lifeline has been used that lifeline gets invalid for the rest of the game.\n\n2.The user is allowed to leave the game at any given instance with the accumilated winnings But if the user guesses an incorrect option then the user looses all of their winnings.\n\n3.There are 3 lifelines that are 50-50, Audience Poll and flip the question.\n\t-> 50 - 50 ===> It removes 2 of the wrong options in the question\n\t->Audience Poll ===> It shows how much vote in 'Percentage' did each option get by the audience and its on the user to make the final call of choosing the correct option.\n\t->Flip the Question ===> It switches the question with a different one from our database.\n\nNow I, a bot hereby begin the game, Kindly Enjoy and earn as much as you can.""")
    print("============================================================")
    return name

def POptions(num : int):
    List = df.options[num].split("//")
    for i in range(4):
        print(f"{i+1}. {List[i]}")

def getAns():
    while True:
        try:
            Ans = int(input("Enter your choice (1/2/3/4 or 5/6/7 for Audience Poll/50:50/Flip) : "))
            if Ans in [1,2,3,4,5,6,7]:
                return Ans
            else:
                print("Invalid choice! Try Again")
                continue
        except:
            print("Invalid choice! Try Again")
            continue

def AnsCheck(num : int , AnsOpt : int) :
    List = df.options[num].split("//")
    Answer = df.answer[num]
    for i in range(len(List)):
        if List[i].lower().strip() == Answer.lower().strip():
            Solution = i+1
    if AnsOpt == Solution:
        return True
    else:
        return False

def quit():
    while True:
        ch = input("Do you want to Quit? (y/n) : ")
        if ch.lower() in ["y" , "n"]:
            if ch.lower() == "y":
                return True
            else:
                return False
        else:
            print("INVALID Selection! Try Again!")
            continue
#MAIN FUNC ==================================================================================
def main(name : str):
    LifeList = ["Audience Poll" , "50:50" , "flip"]
    i = 1
    NumList = []
    while i<=14:
        num = random.randint(1,100) 
        print(f"Question {i} - {df.question[num]}")
        POptions(num)
        if num not in NumList:
            while True:
                Answer = getAns()
                if Answer == 5 :
                    if "Audience Poll" in LifeList:
                        print("Audience is voting...")
                        time.sleep(5)
                        print("Audience has voted!")
                        AudiencePoll(num)
                        LifeList.remove("Audience Poll")
                        POptions(num)
                        continue
                    else:
                        print("LifeLine already Used!")
                        continue

                elif Answer == 6:
                    if "50:50" in LifeList:
                        Fifty50(num)
                        LifeList.remove("50:50")
                        continue
                    else:
                        print("LifeLine already Used!")
                        continue
                elif Answer == 7:
                    if "flip" in LifeList:
                        print("Your New Question is - ")
                        NumList.append(num)
                        LifeList.remove("flip")
                        break
                    else: 
                        print("Lifeline already Used!")
                else :
                    break

            if Answer != 7:
                if AnsCheck(num , Answer) == True:
                    print("Congratulations! Your Answer is Correct!")
                    if quit() == True:
                        ScoreQuit(i)
                        break
                    else:
                        print(f"Next question for {PrizeList[i]}!")
                        NumList.append(num)
                        i += 1
                        continue
                else:
                    print("You got the answer Wrong :(")
                    ScoreWrong(i)
                    NumList.append(num)
                    break
            else: 
                continue
            
        else:
            continue

    if i == 15:
        jackpot()
        i += 1


def getAnsJackpot():
    while True:
        try:
            Ans = int(input("Enter your choice: "))
            if Ans in [1,2,3,4]:
                return Ans
            else:
                print("Invalid choice! Try Again")
                continue
        except:
            print("Invalid choice! Try Again")
            continue


def jackpot():
    print("Congratulations on making it this far!\nYou can no longer use lifelines! \nThis is the last but not the least question:")
    time.sleep(5)
    drumroll = os.path.join("./media/audio/", "drumroll.mp3")
    credit = os.path.join("./media/img/", "credits.mp4")
    #play(AudioSegment.from_mp3(drumroll))
    num = random.randint(101,126)  
    print(f"Question 15 (JACKPOT) - {df.question[num]}")
    POptions(num)
    Answer = getAnsJackpot()
    if AnsCheck(num, Answer) == True:
                    print("Congratulations! Your Answer is Correct!")
                    ScoreQuit(15)
                    print("Thank you for playing!\nCredits")
                    exit(0)
                        
    else:
        print("You got the answer Wrong!\nYou lost the game and the money ꃋᴖ ꃋ")
        exit(0)
        


main(Welcome())

