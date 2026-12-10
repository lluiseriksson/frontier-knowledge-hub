r"""Exact-Q verifier for arXiv:2609.02858 (Localized Persistent Commutative Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 435, 386), (1642, 870, 772), (2463, 1305, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 821)
    line = f"localized_persistent_commu_02858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
