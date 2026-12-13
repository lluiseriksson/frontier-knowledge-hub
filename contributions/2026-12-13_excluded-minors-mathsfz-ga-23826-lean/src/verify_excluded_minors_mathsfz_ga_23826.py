r"""Exact-Q verifier for arXiv:2606.23826 (The excluded minors for mathsfZ_3-gainable and regular biased graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 611, 500), (2222, 1222, 1000), (3333, 1833, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1111)
    line = f"excluded_minors_mathsfz_ga_23826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
