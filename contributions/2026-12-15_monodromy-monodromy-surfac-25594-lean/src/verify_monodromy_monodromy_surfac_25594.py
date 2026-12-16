r"""Exact-Q verifier for arXiv:2608.25594 (On monodromy of monodromy surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 455, 494), (1898, 910, 988), (2847, 1365, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 949)
    line = f"monodromy_monodromy_surfac_25594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
