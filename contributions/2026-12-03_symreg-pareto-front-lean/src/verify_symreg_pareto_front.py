"""Exact-Q audit for arXiv:2612.00395 (Anna V. Kononova, Gabriel Kronberger, Fabricio Olivetti de Franca et al.):
The Long, Winding and Dark Road to Symbolic Recovery:
exact rational verification of bi-objective (error, complexity) Pareto dominance transitivity,
irreflexivity, and non-dominated Pareto front extraction on 5 candidate symbolic expressions."""
from fractions import Fraction
import hashlib

def dominates(a, b):
    return (a[0] <= b[0] and a[1] <= b[1]) and (a[0] < b[0] or a[1] < b[1])

def main():
    checks = []
    # (error, complexity) pairs for 5 symbolic regression candidates:
    cands = [
        (Fraction(1, 10), 12),  # front
        (Fraction(1, 4),  6),   # front
        (Fraction(1, 2),  3),   # front
        (Fraction(1, 2),  8),   # dominated by (1/4, 6) and (1/2, 3)
        (Fraction(3, 4),  10),  # dominated
    ]
    # Verify strict partial order (irreflexive, asymmetric, transitive) on all triples:
    for a in cands:
        assert not dominates(a, a)
        for b in cands:
            if dominates(a, b):
                assert not dominates(b, a)
            for c in cands:
                if dominates(a, b) and dominates(b, c):
                    assert dominates(a, c)
    front = [a for a in cands if not any(dominates(b, a) for b in cands)]
    assert len(front) == 3
    checks.append(f"symreg_pareto_front:strict_po=True,front_size={len(front)}/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SYMREG_PARETO_FRONT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
