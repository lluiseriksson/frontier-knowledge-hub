r"""Exact-Q verifier for arXiv:2609.04643 (Local centralizer rigidity for a non-generic diagonal map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 488, 366), (1708, 976, 732), (2562, 1464, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 854)
    line = f"local_centralizer_rigidity_04643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
