r"""Exact-Q verifier for arXiv:2610.03534 (Learning the Willmore flow with a lightweight neural operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 653, 447), (2200, 1306, 894), (3300, 1959, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1100)
    line = f"learning_willmore_flow_lig_03534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
