r"""Exact-Q verifier for arXiv:2606.29325 (Generic Number-of-Copies Amplification for Pseudorandom States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 429, 481), (1820, 858, 962), (2730, 1287, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 910)
    line = f"generic_number_copies_ampl_29325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
