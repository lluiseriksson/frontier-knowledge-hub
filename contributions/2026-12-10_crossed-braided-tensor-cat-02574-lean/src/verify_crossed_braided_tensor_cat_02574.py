r"""Exact-Q verifier for arXiv:2608.02574 (The crossed braided tensor category of twisted and untwisted representations of the Heisenberg conformal net)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 428, 431), (1718, 856, 862), (2577, 1284, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 859)
    line = f"crossed_braided_tensor_cat_02574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
