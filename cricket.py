'''
A cricket academy wants to analyze player performance. Each player's information is stored as a tuple.

Tuple Format:

(player_id, player_name, runs_scored)

Requirements:

Read N player records from the user and store them as tuples in a list.
Display all player records.
Find and display the player who scored the highest runs.
Find and display the player who scored the lowest runs.
Calculate and display the total runs scored by all players.
Calculate and display the average runs scored.
Display players who scored more than 50 runs.

Test Case:

Input:

Enter number of players: 5

101 Virat 82
102 Rohit 45
103 Gill 120
104 Hardik 38
105 SKY 76

Expected Output:

All Players:
(101, 'Virat', 82)
(102, 'Rohit', 45)
(103, 'Gill', 120)
(104, 'Hardik', 38)
(105, 'SKY', 76)

Highest Scorer:
(103, 'Gill', 120)

Lowest Scorer:
(104, 'Hardik', 38)

Total Runs:
361

Average Runs:
72.2

Players Scoring More Than 50 Runs:
(101, 'Virat', 82)
(103, 'Gill', 120)
(105, 'SKY', 76)'''



n = int(input("Enter number of players: "))

players = []

for i in range(n):
    data = input().split()

    player_id = int(data[0])
    player_name = data[1]
    runs = int(data[2])

    players.append((player_id, player_name, runs))

print("\nAll Players:")
for player in players:
    print(player)

highest = players[0]

for player in players:
    if player[2] > highest[2]:
        highest = player

print("\nHighest Scorer:")
print(highest)

lowest = players[0]

for player in players:
    if player[2] < lowest[2]:
        lowest = player

print("\nLowest Scorer:")
print(lowest)

total = 0

for player in players:
    total = total + player[2]

print("\nTotal Runs:")
print(total)

average = total / n

print("\nAverage Runs:")
print(average)

print("\nPlayers Scoring More Than 50 Runs:")

for player in players:
    if player[2] > 50:
        print(player)