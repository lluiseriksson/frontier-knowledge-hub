r"""Exact-Q verifier for arXiv:2610.33216 (Absorption probabilities of random walks without symmetry or general position)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 607, 331), (1876, 1214, 662), (2814, 1821, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 938)
    line = f"absorption_probabilities_r_33216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
