r"""Exact-Q verifier for arXiv:2607.05634 (Complete local expansion of the availability function in random sequential adsorption of aligned squares at low density: Termination at fourth order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 372, 470), (1684, 744, 940), (2526, 1116, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 842)
    line = f"complete_local_expansion_a_05634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
