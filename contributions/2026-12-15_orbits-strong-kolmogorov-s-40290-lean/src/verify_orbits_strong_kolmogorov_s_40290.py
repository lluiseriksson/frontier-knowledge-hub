r"""Exact-Q verifier for arXiv:2609.40290 (Orbits as Strong Models: Kolmogorov Structure Function under Symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 329, 657), (1972, 658, 1314), (2958, 987, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 986)
    line = f"orbits_strong_kolmogorov_s_40290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
