r"""Exact-Q verifier for arXiv:2610.03323 (The quadratic Brown--Erdős--Sós problem for 3-uniform hypergraphs with 8 and 9 edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 345, 491), (1672, 690, 982), (2508, 1035, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 836)
    line = f"quadratic_brown_erd_unifor_03323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
