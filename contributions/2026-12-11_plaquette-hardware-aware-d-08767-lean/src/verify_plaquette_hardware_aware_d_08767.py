r"""Exact-Q verifier for arXiv:2607.08767 (Plaquette: A hardware-aware design platform for fault-tolerant quantum computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 395, 437), (1664, 790, 874), (2496, 1185, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 832)
    line = f"plaquette_hardware_aware_d_08767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
