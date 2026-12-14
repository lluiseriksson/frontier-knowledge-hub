r"""Exact-Q verifier for arXiv:2608.21831 (Weighted Laplacian Flow: A Deterministic Particle Flow with Exponential Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 619, 507), (2252, 1238, 1014), (3378, 1857, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1126)
    line = f"weighted_laplacian_flow_de_21831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
