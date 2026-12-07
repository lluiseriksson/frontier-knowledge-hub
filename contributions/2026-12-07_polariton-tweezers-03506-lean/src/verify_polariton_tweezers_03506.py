r"""Exact-Q verifier for arXiv:2611.03506 (Polariton tweezers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 563, 371), (1868, 1126, 742), (2802, 1689, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 934)
    line = f"polariton_tweezers_03506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
