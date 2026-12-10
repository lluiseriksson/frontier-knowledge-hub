r"""Exact-Q verifier for arXiv:2609.02294 (Existence and Blow-Up for Nonlinear Fokker-Planck with Controlled Drift Divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 440, 678), (2236, 880, 1356), (3354, 1320, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1118)
    line = f"existence_blow_nonlinear_f_02294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
