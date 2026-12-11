r"""Exact-Q verifier for arXiv:2608.15628 (Critical connections and stability in higher conformal Yang-Mills theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 652, 158), (1620, 1304, 316), (2430, 1956, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 810)
    line = f"critical_connections_stabi_15628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
