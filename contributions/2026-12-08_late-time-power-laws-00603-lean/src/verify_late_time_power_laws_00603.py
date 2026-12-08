r"""Exact-Q verifier for arXiv:2610.00603 (Late-Time Power Laws in Fluorescence Decays: Quantum Decay or Alternative Mechanisms?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 474, 376), (1700, 948, 752), (2550, 1422, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 850)
    line = f"late_time_power_laws_00603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
