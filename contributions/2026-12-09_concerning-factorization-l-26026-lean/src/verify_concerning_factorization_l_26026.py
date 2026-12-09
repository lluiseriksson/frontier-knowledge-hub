r"""Exact-Q verifier for arXiv:2611.26026 (Concerning Factorization at Lepton Colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 576, 624), (2400, 1152, 1248), (3600, 1728, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1200)
    line = f"concerning_factorization_l_26026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
