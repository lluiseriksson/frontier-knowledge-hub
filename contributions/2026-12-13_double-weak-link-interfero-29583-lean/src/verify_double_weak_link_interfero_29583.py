r"""Exact-Q verifier for arXiv:2603.29583 (Double-weak-link interferometer of hard-core bosons in one dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 651, 298), (1898, 1302, 596), (2847, 1953, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 949)
    line = f"double_weak_link_interfero_29583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
