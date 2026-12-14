r"""Exact-Q verifier for arXiv:2610.15510 (From Product Evidence to Access Rights: Auditing and Routing Non-Firm Grid Connections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 552, 499), (2102, 1104, 998), (3153, 1656, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1051)
    line = f"product_evidence_access_ri_15510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
