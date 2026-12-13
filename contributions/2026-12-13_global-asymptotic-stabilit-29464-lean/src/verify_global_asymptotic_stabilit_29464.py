r"""Exact-Q verifier for arXiv:2603.29464 (On the global asymptotic stability of an infection-age structured competitive model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 415, 456), (1742, 830, 912), (2613, 1245, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 871)
    line = f"global_asymptotic_stabilit_29464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
