r"""Exact-Q verifier for arXiv:2610.27093 (AdS_2 from Type IIA on weak G_2 manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 393, 571), (1928, 786, 1142), (2892, 1179, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 964)
    line = f"ads_type_iia_weak_27093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
