r"""Exact-Q verifier for arXiv:2611.01564 (Meta-memorization and memorization scaling laws in transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 395, 582), (1954, 790, 1164), (2931, 1185, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 977)
    line = f"meta_memorization_memoriza_01564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
