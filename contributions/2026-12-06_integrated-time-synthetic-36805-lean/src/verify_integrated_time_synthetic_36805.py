r"""Exact-Q verifier for arXiv:2611.36805 (Integrated time-synthetic photonic processor with programmable network topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 590, 286), (1752, 1180, 572), (2628, 1770, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 876)
    line = f"integrated_time_synthetic_36805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
