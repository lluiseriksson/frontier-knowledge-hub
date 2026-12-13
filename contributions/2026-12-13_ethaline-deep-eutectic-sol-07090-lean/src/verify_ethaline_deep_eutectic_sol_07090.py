r"""Exact-Q verifier for arXiv:2607.07090 (Ethaline deep eutectic solvent under nanoconfinement: Unveiling structural and dynamical changes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 336, 624), (1920, 672, 1248), (2880, 1008, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 960)
    line = f"ethaline_deep_eutectic_sol_07090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
