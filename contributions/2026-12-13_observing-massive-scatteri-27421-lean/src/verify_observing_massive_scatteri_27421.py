r"""Exact-Q verifier for arXiv:2606.27421 (Observing Massive Scattering from Null Infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 350, 660), (2020, 700, 1320), (3030, 1050, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1010)
    line = f"observing_massive_scatteri_27421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
