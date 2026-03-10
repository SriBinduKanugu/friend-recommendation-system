# Friend Recommendation System (Graph - Python)

## Project Overview

This project is a **social network simulator** built using Python.
It uses a **Graph Data Structure (Adjacency List)** to represent users and their friendships.

The system allows users to create connections and receive **friend recommendations based on mutual connections**, similar to real social networking platforms.

---

## Technologies Used

* Python
* Graph Data Structure
* Adjacency List Representation

---

## Features

### 1. Add User

Allows adding a new user to the social network.

Example Output

User added

---

### 2. Add Friendship

Creates a connection between two users.

Example Output

Friendship added

---

### 3. Show Friends

Displays the list of friends for a specific user.

Example

Friends of UserA : ['UserB', 'UserC']

---

### 4. Recommend Friends

Recommends friends based on **mutual connections**.

Example

Recommended friends: ['UserD']

---

### 5. Show Network

Displays the complete graph structure of the social network.

Example

UserA -> ['UserB']
UserB -> ['UserA', 'UserC']
UserC -> ['UserB']

---

### 6. Mutual Friends

Finds mutual friends between two users.

Example

Mutual friends: ['UserB']

---

## Graph Representation

The network is stored using a **dictionary (adjacency list)**.

Example structure

graph = {
"UserA": ["UserB"],
"UserB": ["UserA", "UserC"],
"UserC": ["UserB"]
}

Each user represents a **node**, and friendships represent **edges** in the graph.

---

## How to Run the Project

1. Install Python
2. Download or clone the repository
3. Run the program

Command

python friend_recommendation.py

---

## Sample Menu

1 Add User
2 Add Friendship
3 Show Friends
4 Recommend Friends
5 Exit
6 Show Network
7 Mutual Friends

---

## Learning Outcomes

This project demonstrates:

* Graph Data Structures
* Adjacency List Implementation
* Set Operations in Python
* Social Network Modeling

---
## Author

Sribindu Kanugu
B.Tech Computer Science and Engineering (Data Science) Student

