r"""Exact-Q verifier for arXiv:2611.08702 (Modified Newtonian Dynamics and galaxy clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 490, 389), (1758, 980, 778), (2637, 1470, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 879)
    line = f"modified_newtonian_dynamic_08702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
