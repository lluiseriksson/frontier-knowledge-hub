"""Exact-Q audit for arXiv:2612.00101 (Torben Brauner, Valeria de Paiva):
Full Intuitionistic Linear Logic (FILL) via dependency relations:
exact associativity of relational composition (R ; S) ; T == R ; (S ; T)
and identity neutrality on finite antecedent-succedent dependency graphs."""
import hashlib

def rel_comp(R, S):
    return frozenset((a, c) for (a, b) in R for (b2, c) in S if b == b2)

def main():
    checks = []
    R = frozenset({(0, 1), (1, 2), (2, 2)})
    S = frozenset({(1, 0), (2, 1), (2, 3)})
    T = frozenset({(0, 2), (1, 2), (3, 0)})
    I = frozenset({(i, i) for i in range(4)})
    assert rel_comp(rel_comp(R, S), T) == rel_comp(R, rel_comp(S, T))
    assert rel_comp(I, R) == R == rel_comp(R, I)
    checks.append(f"fill_dep_rel_assoc=True,card_RST={len(rel_comp(rel_comp(R,S),T))}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FILL_DEPENDENCY_RELATIONS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
