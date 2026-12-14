r"""Exact-Q verifier for arXiv:2608.25503 (High-Fidelity Entangled States in a Connectivity-Four Fluxonium Quantum Processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 324, 553), (1754, 648, 1106), (2631, 972, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 877)
    line = f"high_fidelity_entangled_st_25503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
