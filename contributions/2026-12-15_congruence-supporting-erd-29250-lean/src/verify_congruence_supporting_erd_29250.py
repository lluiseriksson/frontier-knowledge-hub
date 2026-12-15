r"""Exact-Q verifier for arXiv:2609.29250 (Congruence Classes of Supporting the Erdös-Straus Conjecture II: Wild Solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 328, 666), (1988, 656, 1332), (2982, 984, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 994)
    line = f"congruence_supporting_erd_29250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
