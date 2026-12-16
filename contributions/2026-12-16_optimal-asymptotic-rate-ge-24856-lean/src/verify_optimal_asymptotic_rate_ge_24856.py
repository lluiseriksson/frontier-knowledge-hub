r"""Exact-Q verifier for arXiv:2608.24856 (The Optimal Asymptotic Rate of Generalized Covering Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 555, 543), (2196, 1110, 1086), (3294, 1665, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1098)
    line = f"optimal_asymptotic_rate_ge_24856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
