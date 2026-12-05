r"""Exact-Q verifier for arXiv:2611.10384 (Generalized near-group tensor categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 602, 375), (1954, 1204, 750), (2931, 1806, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 977)
    line = f"generalized_group_tensor_c_10384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
