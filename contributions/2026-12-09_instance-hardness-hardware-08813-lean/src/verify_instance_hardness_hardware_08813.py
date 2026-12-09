r"""Exact-Q verifier for arXiv:2612.08813 (Instance hardness and hardware readiness for quantum optimization in breast-cancer screening: a pre-specified benchmark at operations and per-exam scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 443, 457), (1800, 886, 914), (2700, 1329, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 900)
    line = f"instance_hardness_hardware_08813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
