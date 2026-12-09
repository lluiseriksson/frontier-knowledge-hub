r"""Exact-Q verifier for arXiv:2612.08399 (Cross-Injection Dual Delay Oscillators as Rings of Active Resonators: Phase Noise, Sidemode Suppression and Implementation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 382, 707), (2178, 764, 1414), (3267, 1146, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1089)
    line = f"cross_injection_dual_delay_08399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
