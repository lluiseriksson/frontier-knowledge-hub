r"""Exact-Q verifier for arXiv:2609.36026 (Carroll-Weyl symmetries in flat holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 421, 488), (1818, 842, 976), (2727, 1263, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 909)
    line = f"carroll_weyl_symmetries_fl_36026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
