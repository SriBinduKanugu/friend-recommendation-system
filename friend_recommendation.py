# Friend Recommendation System using Graph

graph = {}


def add_user(name):
    if name in graph:
        print("User already exists")
    else:
        graph[name] = []
        print("User added")


def add_friendship(u1, u2):

    if u1 not in graph or u2 not in graph:
        print("User not found")
        return

    if u2 in graph[u1]:
        print("Friendship already exists")
        return

    graph[u1].append(u2)
    graph[u2].append(u1)

    print("Friendship added")


def show_friends(user):

    if user not in graph:
        print("User not found")
        return

    print("Friends of", user, ":", graph[user])


def recommend_friends(user):

    if user not in graph:
        print("User not found")
        return

    recommendations = set()

    for friend in graph[user]:
        for f in graph[friend]:
            if f != user and f not in graph[user]:
                recommendations.add(f)

    print("Recommended friends:", list(recommendations))


def show_network():

    print("\nSocial Network Graph:")
    for user in graph:
        print(user, "->", graph[user])


def mutual_friends(u1, u2):

    if u1 not in graph or u2 not in graph:
        print("User not found")
        return

    mutual = set(graph[u1]).intersection(set(graph[u2]))

    print("Mutual friends:", list(mutual))


while True:

    print("\n1 Add User")
    print("2 Add Friendship")
    print("3 Show Friends")
    print("4 Recommend Friends")
    print("5 Exit")
    print("6 Show Network")
    print("7 Mutual Friends")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter user name: ")
        add_user(name)

    elif choice == "2":
        u1 = input("Enter user1: ")
        u2 = input("Enter user2: ")
        add_friendship(u1, u2)

    elif choice == "3":
        user = input("Enter user: ")
        show_friends(user)

    elif choice == "4":
        user = input("Enter user: ")
        recommend_friends(user)

    elif choice == "5":
        print("Exiting program")
        break

    elif choice == "6":
        show_network()

    elif choice == "7":
        u1 = input("Enter first user: ")
        u2 = input("Enter second user: ")
        mutual_friends(u1, u2)

    else:
        print("Invalid choice")