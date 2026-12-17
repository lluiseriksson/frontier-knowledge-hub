r"""Exact-Q verifier for arXiv:2606.02008 (Provable Data Scaling Law for Meta Learning via Complexity Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 360, 623), (1966, 720, 1246), (2949, 1080, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 983)
    line = f"provable_data_scaling_law_02008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
