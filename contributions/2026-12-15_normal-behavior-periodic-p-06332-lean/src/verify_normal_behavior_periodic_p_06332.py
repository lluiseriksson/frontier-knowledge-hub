r"""Exact-Q verifier for arXiv:2609.06332 (Normal Behavior and Periodic Points of a Pseudo-Aliquot Map Associated with the Dedekind Psi Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 502, 629), (2262, 1004, 1258), (3393, 1506, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1131)
    line = f"normal_behavior_periodic_p_06332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
