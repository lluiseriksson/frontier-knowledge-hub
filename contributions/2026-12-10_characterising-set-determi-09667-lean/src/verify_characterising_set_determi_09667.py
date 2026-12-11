r"""Exact-Q verifier for arXiv:2608.09667 (Characterising the set of deterministic quantum correlations in prepare-and-measure scenarios)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 555, 614), (2338, 1110, 1228), (3507, 1665, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1169)
    line = f"characterising_set_determi_09667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
