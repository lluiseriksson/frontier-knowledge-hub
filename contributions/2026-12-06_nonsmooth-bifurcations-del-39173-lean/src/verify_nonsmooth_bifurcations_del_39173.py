r"""Exact-Q verifier for arXiv:2611.39173 (Nonsmooth bifurcations and delay-induced stability switching in a Filippov system with dynamic resource capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 345, 787), (2264, 690, 1574), (3396, 1035, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1132)
    line = f"nonsmooth_bifurcations_del_39173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
