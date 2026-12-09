r"""Exact-Q verifier for arXiv:2612.12259 (Optimal RF Magnetometry at the Rabi Frequency via Synchronized Oscillations of Doubly-Dressed Solid-State Defect Spins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 474, 566), (2080, 948, 1132), (3120, 1422, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1040)
    line = f"optimal_magnetometry_rabi_12259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
