# Pancake Preparation Planning Assignment

## Scenario
This project models an agent cooking pancakes. This scenario captures all of the logical steps required when a person needs to follow a specific order to achieve the final result of cooked pancakes.

## Entities and Objects
* **The Agent:** Human
* **Locations:** Pantry, Fridge, Bowl, and Pan
* **Ingredients:** Flour, Egg, and Milk
* **Final Products:** Batter and Pancake

## Agent Goal
The agent's goal is to navigate the kitchen, gather all necessary ingredients from their respective storage locations, combine them in a bowl to create batter, and finally cook the batter on the stove to create a pancake.

## Why Planning is Needed
A simple reflex agent would fail here because cooking is state-dependent. The agent has to remember if they've already put in certain ingredients or done certain steps before proceeding, which isn't possible with a simple reflex agent.

---

## Predicates/Fluents
* `At(Agent, Location)`: The agent's current location in the kitchen
* `ItemAt(Item, Location)`: The storage location of an ingredient
* `Has(Item)`: The person is currently holding an ingredient
* `In(Item, Bowl)`: The ingredient has been poured into the bowl
* `Mixed(Batter)`: The ingredients in the bowl have been mixed
* `Cooked(Pancake)`: The batter has been cooked

## Action Schemas

### Move(To)
- **Preconditions:** None
- **Add List:** `At(Agent, To)`
- **Delete List:** `At(Agent, [OldLoc])`

### Get(Item)
- **Preconditions:** `At(Agent, Loc)`, `ItemAt(Item, Loc)`
- **Add List:** `Has(Item)`
- **Delete List:** `ItemAt(Item, Loc)`

### Add(Item)
- **Preconditions:** `At(Agent, Bowl)`, `Has(Item)`
- **Add List:** `In(Item, Bowl)`
- **Delete List:** `Has(Item)`

### Mix()
- **Preconditions:** `At(Agent, Bowl)`, `In(Flour, Bowl)`, `In(Egg, Bowl)`, `In(Milk, Bowl)`
- **Add List:** `Mixed(Batter)`
- **Delete List:** `In(Flour, Bowl)`, `In(Egg, Bowl)`, `In(Milk, Bowl)`

### Cook()
- **Preconditions:** `At(Agent, Pan)`, `Mixed(Batter)`
- **Add List:** `Cooked(Pancake)`
- **Delete List:** `Mixed(Batter)`



## Example Problem Instance
* **Initial State:** `At(Agent, Pantry)`, `ItemAt(Flour, Pantry)`, `ItemAt(Egg, Fridge)`, `ItemAt(Milk, Fridge)`
* **Goal State:** `Cooked(Pancake)`