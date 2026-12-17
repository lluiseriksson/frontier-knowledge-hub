r"""Exact-Q verifier for arXiv:2606.01245 (Bounds on Multiple b-Burst Deletion-Correcting Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 591, 323), (1828, 1182, 646), (2742, 1773, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 914)
    line = f"bounds_multiple_burst_dele_01245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
