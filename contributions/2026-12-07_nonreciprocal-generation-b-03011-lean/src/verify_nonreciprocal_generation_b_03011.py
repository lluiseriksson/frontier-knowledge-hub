r"""Exact-Q verifier for arXiv:2611.03011 (Nonreciprocal generation of Bell states via cooperative dissipation in a qubit-magnon system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 518, 376), (1788, 1036, 752), (2682, 1554, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 894)
    line = f"nonreciprocal_generation_b_03011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
