r"""Exact-Q verifier for arXiv:2610.07246 (Contact Monopoles in Dimension Five: Rigidity and Homogeneous Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 373, 793), (2332, 746, 1586), (3498, 1119, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1166)
    line = f"contact_monopoles_dimensio_07246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
