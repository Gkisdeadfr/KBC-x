import pandas as pd
df=pd.read_excel('MainDB.xlsx',engine='openpyxl',index_col="Q_No")
if (__name__=="__main__"):
    #print(df)
    #print(df.question)
    #print(df["question"][1])
    #print(df["answer"][1])
    Temp = df.options[1].split("//")
    for i in range(4):
        print(f"{i+1}. {Temp[i]}")
    n = int(input("Enter your answer(1/2/3/4) : "))
    if Temp[n-1].lower().strip() == df.answer[1].lower().strip():
        print("Correct Answer!")
