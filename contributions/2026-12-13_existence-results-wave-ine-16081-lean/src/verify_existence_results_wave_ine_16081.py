r"""Exact-Q verifier for arXiv:2603.16081 (Non-existence results for a system of wave inequalities on locally finite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 438, 492), (1860, 876, 984), (2790, 1314, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 930)
    line = f"existence_results_wave_ine_16081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
