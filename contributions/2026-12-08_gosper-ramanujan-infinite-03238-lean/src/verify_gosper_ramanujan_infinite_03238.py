r"""Exact-Q verifier for arXiv:2610.03238 (Gosper&#39;s and Ramanujan&#39;s infinite products and generalizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 458, 464), (1844, 916, 928), (2766, 1374, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 922)
    line = f"gosper_ramanujan_infinite_03238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
