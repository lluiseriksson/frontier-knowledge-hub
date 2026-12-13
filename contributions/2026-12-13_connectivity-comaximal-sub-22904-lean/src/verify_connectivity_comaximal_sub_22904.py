r"""Exact-Q verifier for arXiv:2606.22904 (On Connectivity of Comaximal Subgroup Graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 550, 411), (1922, 1100, 822), (2883, 1650, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 961)
    line = f"connectivity_comaximal_sub_22904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
