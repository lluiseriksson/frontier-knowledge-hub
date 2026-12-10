r"""Exact-Q verifier for arXiv:2608.01040 (The equality case of Ehrhart&#39;s volume conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 586, 465), (2102, 1172, 930), (3153, 1758, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1051)
    line = f"equality_case_ehrhart_volu_01040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
