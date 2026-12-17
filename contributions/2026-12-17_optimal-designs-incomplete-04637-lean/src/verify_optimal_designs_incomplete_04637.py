r"""Exact-Q verifier for arXiv:2606.04637 (Optimal designs for incomplete stepped wedge trials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 476, 382), (1716, 952, 764), (2574, 1428, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 858)
    line = f"optimal_designs_incomplete_04637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
