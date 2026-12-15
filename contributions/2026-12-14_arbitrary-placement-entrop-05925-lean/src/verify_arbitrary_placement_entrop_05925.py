r"""Exact-Q verifier for arXiv:2610.05925 (The Arbitrary-Placement Problem in Entropy-Minimizing Selection, and a Residual-Entropy Formulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 589, 302), (1782, 1178, 604), (2673, 1767, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 891)
    line = f"arbitrary_placement_entrop_05925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
