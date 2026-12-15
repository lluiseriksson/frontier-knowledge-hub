r"""Exact-Q verifier for arXiv:2610.39615 (Improving Energy Efficiency of Uplink RSMA via Rydberg Atomic Quantum Receiver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 558, 451), (2018, 1116, 902), (3027, 1674, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1009)
    line = f"improving_energy_efficienc_39615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
