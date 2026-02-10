import collections

def is_applicable(state, action):
    # Checks if an action is applicable to the agennt's current state
    return action['preconditions'].issubset(state)


def apply_action(state, action):
    # Applies action to the current state and returns new state
    return state.difference(action['delete_list']).union(action['add_list'])

def goal_satisfied(state, goal):
    # Checks if the goal has been achieved by checking the current state
    return goal.issubset(state)


def get_actions(state, actions):
    # Checks dictionary and returns all possible actions 
    return [a for a in actions if is_applicable(state, a)]


def forward_search(initial_state, goal, actions):
    state_explored = 0
    queue = collections.deque([(initial_state, [])])
    state_visited = {frozenset(initial_state)}

    # Iterate while queue isn't empty
    while queue:
        state, plan = queue.popleft()
        state_explored += 1

        # If goal has been met, return the plan and number of states visited
        if goal_satisfied(state, goal):
            return plan, state_explored

        # Check state after applying action
        for action in get_actions(state, actions):
            next_state = apply_action(state, action)
            frozen = frozenset(next_state)
            
            # Check if state has been visited
            if frozen not in state_visited:
                state_visited.add(frozen)
                queue.append((next_state, plan + [action['name']]))

    return None, state_explored


def main():
    actions = [
        {'name': 'Move(Pantry)', 'preconditions': set(), 'add_list': {'At(Agent, Pantry)'}, 'delete_list': {'At(Agent, Fridge)', 'At(Agent, Bowl)', 'At(Agent, Pan)'}},
        {'name': 'Move(Fridge)', 'preconditions': set(), 'add_list': {'At(Agent, Fridge)'}, 'delete_list': {'At(Agent, Pantry)', 'At(Agent, Bowl)', 'At(Agent, Pan)'}},
        {'name': 'Move(Bowl)',   'preconditions': set(), 'add_list': {'At(Agent, Bowl)'},   'delete_list': {'At(Agent, Pantry)', 'At(Agent, Fridge)', 'At(Agent, Pan)'}},
        {'name': 'Move(Pan)',    'preconditions': set(), 'add_list': {'At(Agent, Pan)'},    'delete_list': {'At(Agent, Pantry)', 'At(Agent, Fridge)', 'At(Agent, Bowl)'}},
        
        {'name': 'Get(Flour)', 'preconditions': {'At(Agent, Pantry)', 'ItemAt(Flour, Pantry)'}, 'add_list': {'Has(Flour)'}, 'delete_list': {'ItemAt(Flour, Pantry)'}},
        {'name': 'Get(Egg)',   'preconditions': {'At(Agent, Fridge)', 'ItemAt(Egg, Fridge)'},   'add_list': {'Has(Egg)'},   'delete_list': {'ItemAt(Egg, Fridge)'}},
        {'name': 'Get(Milk)',  'preconditions': {'At(Agent, Fridge)', 'ItemAt(Milk, Fridge)'},  'add_list': {'Has(Milk)'},  'delete_list': {'ItemAt(Milk, Fridge)'}},
        
        {'name': 'Add(Flour)', 'preconditions': {'At(Agent, Bowl)', 'Has(Flour)'}, 'add_list': {'In(Flour, Bowl)'}, 'delete_list': {'Has(Flour)'}},
        {'name': 'Add(Egg)',   'preconditions': {'At(Agent, Bowl)', 'Has(Egg)'},   'add_list': {'In(Egg, Bowl)'},   'delete_list': {'Has(Egg)'}},
        {'name': 'Add(Milk)',  'preconditions': {'At(Agent, Bowl)', 'Has(Milk)'},  'add_list': {'In(Milk, Bowl)'},  'delete_list': {'Has(Milk)'}},
        
        {'name': 'Mix()', 'preconditions': {'At(Agent, Bowl)', 'In(Flour, Bowl)', 'In(Egg, Bowl)', 'In(Milk, Bowl)'}, 'add_list': {'Mixed(Batter)'}, 'delete_list': {'In(Flour, Bowl)', 'In(Egg, Bowl)', 'In(Milk, Bowl)'}},
        {'name': 'Cook()', 'preconditions': {'At(Agent, Pan)', 'Mixed(Batter)'}, 'add_list': {'Cooked(Pancake)'}, 'delete_list': {'Mixed(Batter)'}}
    ]

    initial_state = {'At(Agent, Pantry)', 'ItemAt(Flour, Pantry)', 'ItemAt(Egg, Fridge)', 'ItemAt(Milk, Fridge)'}
    
    goal = {'Cooked(Pancake)'}

    plan, count = forward_search(initial_state, goal, actions)

    if plan:
        print(f"Found in {count} states:")
        for i, step in enumerate(plan, 1):
            print(f"{i}. {step}")
        print(f"\nPlan Length: {len(plan)}")
    else:
        print("No plan found.")

if __name__ == "__main__":
    main()