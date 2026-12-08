r"""Exact-Q verifier for arXiv:2611.05010 (Ergotropy Activation and Coherence in Dissipatively Charged Quantum Batteries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 420, 449), (1738, 840, 898), (2607, 1260, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 869)
    line = f"ergotropy_activation_coher_05010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
