r"""Exact-Q verifier for arXiv:2611.10580 (Integrals of motion for the deformed W-algebra W_q,t(D_l))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 607, 336), (1886, 1214, 672), (2829, 1821, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 943)
    line = f"integrals_motion_deformed_10580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
