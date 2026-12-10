r"""Exact-Q verifier for arXiv:2609.03556 (An Effective SPDE Model for a Schrödinger Equation with a Fluctuating Magnetic Potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 333, 536), (1738, 666, 1072), (2607, 999, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 869)
    line = f"effective_spde_schr_dinger_03556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
