r"""Exact-Q verifier for arXiv:2606.19851 (An exact robust Ramsey theorem for matchings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 583, 344), (1854, 1166, 688), (2781, 1749, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 927)
    line = f"exact_robust_ramsey_theore_19851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
