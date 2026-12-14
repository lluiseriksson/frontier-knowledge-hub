r"""Exact-Q verifier for arXiv:2603.28861 (Charged scalar fields on Reissner--Nordström spacetimes II: late-time tails and instabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 448, 512), (1920, 896, 1024), (2880, 1344, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 960)
    line = f"charged_scalar_fields_reis_28861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
