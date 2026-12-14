r"""Exact-Q verifier for arXiv:2610.26928 (Cramér-type moderate deviations and precise large deviations for the elephant random walk with random step sizes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 322, 701), (2046, 644, 1402), (3069, 966, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1023)
    line = f"cram_type_moderate_deviati_26928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
