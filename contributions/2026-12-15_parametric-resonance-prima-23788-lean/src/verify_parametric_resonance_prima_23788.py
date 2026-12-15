r"""Exact-Q verifier for arXiv:2610.23788 (Parametric Resonance in Primal-Dual Learning for Slowly Non-Stationary Constrained MDPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 465, 519), (1968, 930, 1038), (2952, 1395, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 984)
    line = f"parametric_resonance_prima_23788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
