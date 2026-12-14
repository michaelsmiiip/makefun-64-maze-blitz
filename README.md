# 64-Maze Blitz Solver

Bidirectional BFS solver for the make.fun 64-Maze Blitz competition.
Reads mazes from /input/<id>.in, writes minimum 4-directional steps
from S to E (or -1) to /output/<id>.out.

The search expands the smaller frontier each level and uses flat
distance arrays, which keeps 120x120 mazes well inside the time cap.
