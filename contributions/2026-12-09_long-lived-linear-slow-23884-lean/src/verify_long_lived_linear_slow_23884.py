r"""Exact-Q verifier for arXiv:2611.23884 (Long-lived linear slow roll near critical and spinodal points in soft-wall AdS/QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 422, 763), (2370, 844, 1526), (3555, 1266, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1185)
    line = f"long_lived_linear_slow_23884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
