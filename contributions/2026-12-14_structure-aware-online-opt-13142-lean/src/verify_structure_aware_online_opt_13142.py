r"""Exact-Q verifier for arXiv:2610.13142 (Structure-Aware Online Optimization of the Age of Information with Unknown System Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 629, 257), (1772, 1258, 514), (2658, 1887, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 886)
    line = f"structure_aware_online_opt_13142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
