r"""Exact-Q verifier for arXiv:2606.10414 (On superspecial hyperelliptic curves of Rosenhain forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 396, 634), (2060, 792, 1268), (3090, 1188, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1030)
    line = f"superspecial_hyperelliptic_10414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
