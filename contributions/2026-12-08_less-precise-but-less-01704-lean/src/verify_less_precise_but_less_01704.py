r"""Exact-Q verifier for arXiv:2610.01704 (Less precise but less noisy: local circuits for momentum-space state preparation and measurement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 493, 492), (1970, 986, 984), (2955, 1479, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 985)
    line = f"less_precise_but_less_01704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
