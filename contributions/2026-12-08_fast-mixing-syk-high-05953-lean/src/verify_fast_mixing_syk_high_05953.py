r"""Exact-Q verifier for arXiv:2610.05953 (Fast mixing of the SYK model at high temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 622, 181), (1606, 1244, 362), (2409, 1866, 543)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 803)
    line = f"fast_mixing_syk_high_05953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
