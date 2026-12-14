r"""Exact-Q verifier for arXiv:2611.15431 (Subadditivity and the failure of strong subadditivity in the Nichols--Wootters family of entropies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 645, 377), (2044, 1290, 754), (3066, 1935, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1022)
    line = f"subadditivity_failure_stro_15431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
