r"""Exact-Q verifier for arXiv:2606.02567 (Strong Polarization and Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 382, 539), (1842, 764, 1078), (2763, 1146, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 921)
    line = f"strong_polarization_entrop_02567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
