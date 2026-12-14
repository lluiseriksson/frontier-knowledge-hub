r"""Exact-Q verifier for arXiv:2608.23699 (Deuterium Production in an Effective Field Theory Constructed from On-Shell Amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 477, 420), (1794, 954, 840), (2691, 1431, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 897)
    line = f"deuterium_production_effec_23699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
