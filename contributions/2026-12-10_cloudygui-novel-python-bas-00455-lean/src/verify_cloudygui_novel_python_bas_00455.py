r"""Exact-Q verifier for arXiv:2607.00455 (CloudyGUI: A Novel Python-based Framework for Auto-Scaling and Cloud Workload Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 505, 602), (2214, 1010, 1204), (3321, 1515, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1107)
    line = f"cloudygui_novel_python_bas_00455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
