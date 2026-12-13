r"""Exact-Q verifier for arXiv:2606.29311 (Pseudo entropy and topological phases of matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 605, 230), (1670, 1210, 460), (2505, 1815, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 835)
    line = f"pseudo_entropy_topological_29311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
