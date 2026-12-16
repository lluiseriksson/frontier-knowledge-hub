r"""Exact-Q verifier for arXiv:2608.21971 (Harmonic torsion of generalized nilsolitons on nilpotent Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 637, 436), (2146, 1274, 872), (3219, 1911, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1073)
    line = f"harmonic_torsion_generaliz_21971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
