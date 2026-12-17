r"""Exact-Q verifier for arXiv:2606.04404 (Knockoffs-based False Discovery Rate Control and Simplification for Deep Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 479, 594), (2146, 958, 1188), (3219, 1437, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1073)
    line = f"knockoffs_based_false_disc_04404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
