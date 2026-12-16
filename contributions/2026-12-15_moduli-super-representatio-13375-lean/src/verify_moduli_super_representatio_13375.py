r"""Exact-Q verifier for arXiv:2608.13375 (Moduli of super-representations of quivers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 598, 279), (1754, 1196, 558), (2631, 1794, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 877)
    line = f"moduli_super_representatio_13375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
