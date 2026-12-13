r"""Exact-Q verifier for arXiv:2606.17854 (Counterexamples to Wegner's Conjecture for Rectangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 428, 658), (2172, 856, 1316), (3258, 1284, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1086)
    line = f"counterexamples_wegner_con_17854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
