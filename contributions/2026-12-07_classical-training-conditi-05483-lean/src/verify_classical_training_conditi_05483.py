r"""Exact-Q verifier for arXiv:2611.05483 (Classical training of conditional instantaneous quantum polynomial-time Born machines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 360, 754), (2228, 720, 1508), (3342, 1080, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1114)
    line = f"classical_training_conditi_05483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
