import numpy as np
import numpy.random as random
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import json
import random
import math


map = mpimg.imread("map.png")

#load 30 US state capitals and their coordinates onto the map

with open('capitals.json', 'r') as capitals_files:
    capitals = json.load(capitals_files)

capitals_list = list(capitals.items())
capitals_list = [(c[0], tuple(c[1])) for c in capitals_list]

def CoordStrip(path): #returns a single coordinate with its corresponding capital stripped.
    _, coord = path
    return coord

def CoordsStrip(path): #returns the capitals_list with the capital names stripped, only returning coordinates.
    return [coords for _, coords in path]

def show_path(path_, starting_city, w=35, h=15): #plot the TSP's path over the map of the states.
    path = CoordsStrip(path_)
    x, y = list(zip(*path))

    _, (x0, y0) = starting_city

    plt.imshow(map)
    plt.plot(x0, y0, 'y*', markersize=15)  # y* = yellow star for starting point
    plt.plot(x + x[:1], y + y[:1])  # include the starting point at the end of path
    plt.axis("off")
    fig = plt.gcf()
    fig.set_size_inches([w, h])

####### Simulated Annealing Portion #######

def TempSchedule(t, a, T_0, Tmin=1e-12): #simulated annealing temp schedule, t is likely just the iteration loop we runnin
    #Temp = (a**(t))*T_0
    #return Temp
    return max(T_0 * (a**t), Tmin)



def RandomPath(capitals, n): #n is the number of cities in the path, for full deployment this is 30.
    return random.sample(capitals, n) #returns n number of random cities in a random order. (city and coordinate)



def PairwiseExchange(List1): #this function likely isn't working properly.
    SwappedList = List1.copy()
    r1 = random.randint(0, len(SwappedList)-1)
    r2 = random.randint(0, len(SwappedList)-1)
    if r1 == r2:
        r2 = random.randint(0, len(SwappedList)-1)
    else:
        SwappedList[r1], SwappedList[r2] = SwappedList[r2], SwappedList[r1]
    return SwappedList



def PathLength(Path):
    TotalPath = Path + [Path[0]] #ensures an easy way to find lengths between each pair of points, remembering that the start and end points are of course connected.
    TotalPathCoords = CoordsStrip(TotalPath)
    x = [x for x, _ in TotalPathCoords] #array of x coords isolated
    y = [y for _, y in TotalPathCoords] #array of y coords isolated
    PathLength = 0.0
    
    for i in range(len(TotalPath)-1):
        DeltaX = x[i] - x[i + 1]
        DeltaY = y[i] - y[i + 1]
        Dist = math.sqrt((DeltaX**2) + (DeltaY**2))
        PathLength += Dist

    return PathLength



def ProbFunction(d_new, d_old, N, a, T_0): #needs to actually be tested.

    if d_new < d_old:
        return True

    exponent = -((d_new - d_old)/TempSchedule(N, a, T_0))
    
    if exponent < -700:
        return False
    
    P = math.exp(exponent)
    RandomNumber = random.random()
    if RandomNumber <= P:
        return True
    else:
        return False
    
    



def SimulatedAnnealing(a, T_0, N, n): #N is timesteps, T_0 is starting temperature, a is decay factor, n is number of cities

    CurrentPath = RandomPath(capitals_list, n)
    for t in range(N):

        T = TempSchedule(t, a, T_0)

        if T < 1e-6:
            break

        ProposedPath = PairwiseExchange(CurrentPath)

        d_old = PathLength(CurrentPath)
        d_new = PathLength(ProposedPath)

        if ProbFunction(d_new, d_old, t, a, T_0):
            CurrentPath = ProposedPath

    return CurrentPath
        
path = SimulatedAnnealing(0.9999, 1e+10, 1000000000000, 30)
print(path)
print(PathLength(path))
show_path(path, path[0])