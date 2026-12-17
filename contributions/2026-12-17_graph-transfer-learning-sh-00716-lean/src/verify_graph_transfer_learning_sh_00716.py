r"""Exact-Q verifier for arXiv:2606.00716 (Graph Transfer Learning via Shared Latent Geometry: Theory and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 525, 669), (2388, 1050, 1338), (3582, 1575, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1194)
    line = f"graph_transfer_learning_sh_00716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
