
MonsterHP=20
while True:
    choice=input('what do you want to use slash=2DPH kick=3DPH magicbaal=4DPH')

    if choice=='slash':
        MonsterHP=MonsterHP-2
        print('monster is hurt by 2DPH')
        print(MonsterHP)

    elif choice=='kick':
        MonsterHP=MonsterHP-3
        print('monster is hurt by 3DPH')
        print(MonsterHP)

    elif choice=='magicball':
        MonsterHP=MonsterHP-4
        print('monster is hurt by 4DPH')
        print(MonsterHP)

    elif MonsterHP<=0:
        print('it has fallen')
        break
    

    else:
        print('you wrote it wrong')