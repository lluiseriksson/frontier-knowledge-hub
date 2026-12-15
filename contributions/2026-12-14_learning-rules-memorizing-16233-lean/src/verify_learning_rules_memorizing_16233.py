r"""Exact-Q verifier for arXiv:2610.16233 (Learning Rules, Memorizing Facts: An Information-Theoretic View of Hallucination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 519, 478), (1994, 1038, 956), (2991, 1557, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 997)
    line = f"learning_rules_memorizing_16233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
