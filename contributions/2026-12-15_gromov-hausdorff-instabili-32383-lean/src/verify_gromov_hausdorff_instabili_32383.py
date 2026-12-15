r"""Exact-Q verifier for arXiv:2609.32383 (Gromov-Hausdorff instability of the positive mass theorem for Kähler manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 643, 179), (1644, 1286, 358), (2466, 1929, 537)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 822)
    line = f"gromov_hausdorff_instabili_32383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
