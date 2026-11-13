
def unify_var(var, x, subst):
    if var in subst:
        return unify_term(subst[var], x, subst)

    if x in subst:
        return unify_term(var, subst[x], subst)

    if var == x:
        return subst

    if occurs(var, x, subst):
        return None

    subst[var] = x
    return subst


def occurs(var, x, subst):
    if var == x:
        return True

    if isinstance(x, tuple):
        return any(occurs(var, item, subst) for item in x[1:])

    if isinstance(x, str) and x in subst:
        return occurs(var, subst[x], subst)

    return False


def unify_term(x, y, subst):
    if subst is None:
        return None

    if x == y:
        return subst

    if isinstance(x, str) and x.startswith("?"):
        return unify_var(x, y, subst)

    if isinstance(y, str) and y.startswith("?"):
        return unify_var(y, x, subst)

    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None

        for a, b in zip(x[1:], y[1:]):
            subst = unify_term(a, b, subst)
            if subst is None:
                return None

        return subst

    return None


def unify(p1, p2):
    if p1[0] != p2[0]:
        return "FAILURE"

    if len(p1) != len(p2):
        return "FAILURE"

    subst = {}

    for a, b in zip(p1[1:], p2[1:]):
        subst = unify_term(a, b, subst)

        if subst is None:
            return "FAILURE"

    return subst


# Hardcoded statements
p1 = ("eats", "?x", "banana")
p2 = ("eats", "monkey", "banana")

# Perform unification
result = unify(p1, p2)

print("First Statement:", p1)
print("Second Statement:", p2)
print("Unification Result:", result)
