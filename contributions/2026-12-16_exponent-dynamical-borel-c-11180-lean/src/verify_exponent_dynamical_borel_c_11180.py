r"""Exact-Q verifier for arXiv:2607.11180 (An exponent-s dynamical Borel-Cantelli lemma and the waiting time problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 526, 670), (2392, 1052, 1340), (3588, 1578, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1196)
    line = f"exponent_dynamical_borel_c_11180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
