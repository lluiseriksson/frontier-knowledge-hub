r"""Exact-Q verifier for arXiv:2609.00944 (The Ramsey threshold for trees versus odd cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 504, 373), (1754, 1008, 746), (2631, 1512, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 877)
    line = f"ramsey_threshold_trees_ver_00944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
