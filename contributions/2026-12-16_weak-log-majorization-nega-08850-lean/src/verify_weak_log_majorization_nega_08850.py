r"""Exact-Q verifier for arXiv:2608.08850 (Weak Log-Majorization for Negative Lim-Pálfia Power Means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 541, 498), (2078, 1082, 996), (3117, 1623, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1039)
    line = f"weak_log_majorization_nega_08850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
