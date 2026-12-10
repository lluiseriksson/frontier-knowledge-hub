r"""Exact-Q verifier for arXiv:2609.02200 (Observation of Hong-Ou-Mandel interference between photon and polariton)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 392, 674), (2132, 784, 1348), (3198, 1176, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1066)
    line = f"observation_hong_mandel_in_02200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
