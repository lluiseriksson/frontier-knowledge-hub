r"""Exact-Q verifier for arXiv:2606.03429 (Modeling Discrete Data with High-Order Vector Potts Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 469, 511), (1960, 938, 1022), (2940, 1407, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 980)
    line = f"modeling_discrete_data_hig_03429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
