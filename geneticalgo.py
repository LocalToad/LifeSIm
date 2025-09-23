
from random import randint
from gui_test import game

total_children = 100
max_turns = 25
max_gens = 1000
turn_inc = 50
#for child in children:
    #fitness = game(child)
    #index = children.index(child)
def pop_children(max, turns):
    children = []
    for i in range(max):
        child = list()
        for j in range(turns):
            child.append(randint(0,2))
        children.append(child)
    print(children)
    return children
def test(children, best_set=None):
    children_fitness = list()
    for child in children:
        print(child)
        fitness = game(child,best_set)
        if fitness == None:
            fitness = 1000
        elif fitness == "Win":
            fitness = 0
        print(fitness)
        children_fitness.append(fitness)
    print(children_fitness)
    return children_fitness
def mutate(parent,turns):
    new_move = randint(0,2)
    move_index = randint(1,turns)
    while new_move == parent[-move_index]:
        new_move = randint(0,2)
    parent[-move_index] = new_move
    return parent
def tourny(children, fitness, total_children,turns):
    spots = list()
    new_gen = []
    for i in range(total_children):
        no = randint(0,int(total_children)-1)
        while no in spots:
            no = randint(0,int(total_children)-1)
        spots.append(no)
    print(spots)
    for i in range(int(total_children/2)):
        if i == 0:
            j = 0
        elif i > 0:
            k = i-1
            j = i + k
        a = 0
        b = 0
        for spot in spots:
            if spot == j:
                a = spots.index(spot)
            if spot == j+1:
                b = spots.index(spot)
        if fitness[a] > fitness[b]:
            new_gen.append(children[b])
            #print(new_gen)
            mutated = mutate(children[b].copy(),turns)
            #print(mutated)
            new_gen.append(mutated)
            #print(new_gen)
        elif fitness[a] < fitness[b]:
            new_gen.append(children[a])
            #print(new_gen)
            mutated = mutate(children[a].copy(),turns)
            #print(mutated)
            new_gen.append(mutated)
            #print(new_gen)
        else:
            i = randint(0, 1)
            if i == 0:
                new_gen.append(children[b])
                #print(new_gen)
                mutated = mutate(children[b].copy(),turns)
                #print(mutated)
                new_gen.append(mutated)
                #print(new_gen)
            elif i == 1:
                new_gen.append(children[a])
                #print(new_gen)
                mutated = mutate(children[a].copy(),turns)
                #print(mutated)
                new_gen.append(mutated)
                #print(new_gen)
    #print(new_gen)
    #print("that is new gen")
    return new_gen
def update_max_turns(gen, turns):
    for child in gen:
        i = turns - len(child)+1
        for j in range(i):
            child.append(randint(0,2))
    return gen
def seed(best_set, total_children,turns):
    count = 0
    next_gen = []
    print(best_set)
    while count < total_children:
        next_gen.append(best_set.copy())
        count += 1
    print(next_gen)
    for child in next_gen:
        for i in range(turns):
            new_move = randint(0,2)
            child.append(new_move)
            print(child)
    return next_gen
def main(total_children, max_turns, max_gens, turn_inc,next_gen=None, base=False):
    i = 1
    j = 1
    best_set = []
    if next_gen is None:
        next_gen = []
    while j != max_gens/turn_inc:
        if i == 1 and base == False:
            next_gen = pop_children(total_children, max_turns)
            fitness = test(next_gen)
        else:
            fitness = test(next_gen)
        next_gen = tourny(next_gen, fitness, total_children,max_turns)
        i += 1
        print(i)
        if i == turn_inc:
            lowest = min(fitness)
            index_list = list()
            for fit in fitness:
                if fit == lowest:
                    index_list.append(fitness.index(fit))
            print(index_list)
            if len(index_list) == 1:
                for move in next_gen[index_list[0]]:
                    best_set.append(move)
                next_gen = seed(best_set,total_children,max_turns)
            else:
                length = len(index_list)-1
                index = randint(0, length)
                for move in next_gen[index_list[index]]:
                    best_set.append(move)
                next_gen = seed(best_set,total_children,max_turns)
            print(best_set)
            i = 1
            base = True
            j += 1
        print(next_gen)



main(total_children, max_turns, max_gens, turn_inc)
