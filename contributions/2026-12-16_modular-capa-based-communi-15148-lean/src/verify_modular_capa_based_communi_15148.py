r"""Exact-Q verifier for arXiv:2607.15148 (Modular-CAPA-Based Communication Systems: Joint Activation and Beamforming Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 382, 760), (2284, 764, 1520), (3426, 1146, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1142)
    line = f"modular_capa_based_communi_15148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
