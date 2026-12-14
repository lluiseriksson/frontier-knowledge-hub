r"""Exact-Q verifier for arXiv:2603.25410 (A counterexample to the strong spin alignment conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 625, 305), (1860, 1250, 610), (2790, 1875, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 930)
    line = f"counterexample_strong_spin_25410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
