games={}
for i in range(5):
    g=input("Game: ")
    if g in games:
        games[g]+=1
    else:
        games[g]=1
print(games)
print("Most popular:",max(games,key=games.get))