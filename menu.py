import os
os.system('cls')
tasks=[]
while True :
    os.system('cls')
    print('1. add to menu ')
    print('2. check the menu ')
    print('3. exit ')
    choice=input('select the action you want by numbers = ')
    if choice=='1' :
        task=input(' enter the item = ')
        tasks.append(task)
        print('Item added ')
    elif choice=='2' :
        if len(tasks)==0 :
            print(' there is no item ')
        else :
            for i, task in enumerate(tasks, start=1) :
                print(f'{i}. {task}')
        input('press enter to continue ')   

    elif choice=='3' :
        print(' exited ')
        break
    else :
        print(' please enter numbers 1,2,3')
        input('press enter to continue ')
            


