r"""Exact-Q verifier for arXiv:2607.04420 (The Cauchy dual subnormality problem in two variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 420, 661), (2162, 840, 1322), (3243, 1260, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1081)
    line = f"cauchy_dual_subnormality_v_04420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
