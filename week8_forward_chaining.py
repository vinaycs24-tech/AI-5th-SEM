class KnowledgeBase:
    def __init__(self):
        self.facts = set()
        self.rules = []

    def tell(self, fact_or_rule):
        if isinstance(fact_or_rule, Rule):
            self.rules.append(fact_or_rule)
        else:
            self.facts.add(fact_or_rule)

    def ask(self, query):
        """
        Resolves a query using forward chaining.
        Returns True if the query can be inferred from the KB, otherwise False.
        """
        inferred = set(self.facts)
        added = True
        
        print(f"Resolving query: '{query}'")
        print(f"Initial KB Facts: {inferred}\n")
        
        if query in inferred:
            return True

        step = 1
        while added:
            added = False
            for rule in self.rules:
                if rule.conclusion in inferred:
                    continue
                
                if rule.premises.issubset(inferred):
                    inferred.add(rule.conclusion)
                    print(f"Step {step}: Inferred '{rule.conclusion}' via rule [{rule}]")
                    added = True
                    step += 1
                    
                    if rule.conclusion == query:
                        print(f"\nSuccess! Query '{query}' is proven true.")
                        return True
                    break
                    
        print(f"\nFailed: Query '{query}' cannot be proven.")
        return False

# --- Usage with the Knowledge Base ---
kb = KnowledgeBase()

# Adding facts to the KB
kb.tell('Robert is American')
kb.tell('Robert owns missiles')
kb.tell('Nation X is an enemy of America')

# Adding rules to the KB
kb.tell(Rule(['Robert is American', 'Robert has weapons', 'Nation X is hostile'], 'Robert is a criminal'))
kb.tell(Rule(['Nation X is an enemy of America'], 'Nation X is hostile'))
kb.tell(Rule(['Robert owns missiles'], 'Robert has weapons'))

# Resolve the query "Robert is a criminal"
result = kb.ask('Robert is a criminal')
print(f"Result: {result}")
