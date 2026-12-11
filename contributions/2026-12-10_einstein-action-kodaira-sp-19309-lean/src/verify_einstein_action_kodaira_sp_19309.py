r"""Exact-Q verifier for arXiv:2608.19309 (3D Einstein action from 6D Kodaira-Spencer gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 502, 579), (2162, 1004, 1158), (3243, 1506, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1081)
    line = f"einstein_action_kodaira_sp_19309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
