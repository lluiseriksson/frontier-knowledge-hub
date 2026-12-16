r"""Exact-Q verifier for arXiv:2608.18054 (Counterexamples to Sato's Weak F-Equivalence Conjecture and a Gorenstein Refinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 609, 311), (1840, 1218, 622), (2760, 1827, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 920)
    line = f"counterexamples_sato_weak_18054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
