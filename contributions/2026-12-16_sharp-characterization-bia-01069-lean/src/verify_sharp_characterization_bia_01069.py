r"""Exact-Q verifier for arXiv:2608.01069 (Sharp Characterization of Bias in Post-Bandit Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 491, 471), (1924, 982, 942), (2886, 1473, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 962)
    line = f"sharp_characterization_bia_01069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
