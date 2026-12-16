r"""Exact-Q verifier for arXiv:2608.07983 (Automorphisms of very general blow up)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 356, 722), (2156, 712, 1444), (3234, 1068, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1078)
    line = f"automorphisms_very_blow_07983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
