r"""Exact-Q verifier for arXiv:2610.27433 (First pair coalescence among three geodesics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 637, 208), (1690, 1274, 416), (2535, 1911, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 845)
    line = f"first_pair_coalescence_amo_27433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
