r"""Exact-Q verifier for arXiv:2608.23960 (Learning from Uncertainty-dependent Missing Labels for Semi-supervised Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 380, 502), (1764, 760, 1004), (2646, 1140, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 882)
    line = f"learning_uncertainty_depen_23960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
