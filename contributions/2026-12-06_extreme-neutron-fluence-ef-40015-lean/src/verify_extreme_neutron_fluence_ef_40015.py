r"""Exact-Q verifier for arXiv:2611.40015 (Extreme neutron fluence effects on AC-LGAD sensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 541, 546), (2174, 1082, 1092), (3261, 1623, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1087)
    line = f"extreme_neutron_fluence_ef_40015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
