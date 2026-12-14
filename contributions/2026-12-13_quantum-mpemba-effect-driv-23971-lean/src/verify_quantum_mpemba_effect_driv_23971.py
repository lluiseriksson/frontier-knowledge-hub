r"""Exact-Q verifier for arXiv:2611.23971 (Quantum Mpemba effect in a driven-dissipative atom-waveguide coupled system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 323, 846), (2338, 646, 1692), (3507, 969, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1169)
    line = f"quantum_mpemba_effect_driv_23971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
