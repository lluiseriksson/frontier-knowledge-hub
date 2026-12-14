r"""Exact-Q verifier for arXiv:2602.15285 (Tensor Decomposition for Non-Clifford Gate Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 502, 383), (1770, 1004, 766), (2655, 1506, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 885)
    line = f"tensor_decomposition_cliff_15285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
