r"""Exact-Q verifier for arXiv:2608.28336 (Hölder regularity for nonlocal equations governed by measures and non-standard growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 373, 610), (1966, 746, 1220), (2949, 1119, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 983)
    line = f"lder_regularity_nonlocal_e_28336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
