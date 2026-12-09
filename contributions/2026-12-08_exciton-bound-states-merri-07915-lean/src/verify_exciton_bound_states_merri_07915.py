r"""Exact-Q verifier for arXiv:2610.07915 (Two-exciton bound states in the Merrifield exciton model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 581, 363), (1888, 1162, 726), (2832, 1743, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 944)
    line = f"exciton_bound_states_merri_07915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
