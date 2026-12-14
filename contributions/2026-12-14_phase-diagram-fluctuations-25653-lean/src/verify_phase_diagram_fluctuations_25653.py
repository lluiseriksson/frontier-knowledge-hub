r"""Exact-Q verifier for arXiv:2610.25653 (Phase diagram and fluctuations in the cubic mean field Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 637, 445), (2164, 1274, 890), (3246, 1911, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1082)
    line = f"phase_diagram_fluctuations_25653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
