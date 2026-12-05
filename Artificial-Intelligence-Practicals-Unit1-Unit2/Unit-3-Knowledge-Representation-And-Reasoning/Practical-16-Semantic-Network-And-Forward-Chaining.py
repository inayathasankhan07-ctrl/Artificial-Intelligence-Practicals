# Semantic Network

knowledge = {
    "Dog": ["Animal"],
    "Cat": ["Animal"],
    "Animal": ["Living Thing"],
    "Living Thing": []
}

facts = ["Dog"]

def forward_chaining(facts):
    new_facts = set(facts)

    while True:
        added = False

        for fact in list(new_facts):
            for relation in knowledge.get(fact, []):
                if relation not in new_facts:
                    new_facts.add(relation)
                    added = True

        if not added:
            break

    return new_facts


result = forward_chaining(facts)

print("Known Facts:")
for fact in result:
    print(fact)