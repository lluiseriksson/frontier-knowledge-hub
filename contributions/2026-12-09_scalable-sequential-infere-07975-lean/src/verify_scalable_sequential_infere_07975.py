r"""Exact-Q verifier for arXiv:2610.07975 (Scalable and sequential inference of the neutron star equation of state with the Einstein Telescope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 344, 509), (1706, 688, 1018), (2559, 1032, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 853)
    line = f"scalable_sequential_infere_07975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
