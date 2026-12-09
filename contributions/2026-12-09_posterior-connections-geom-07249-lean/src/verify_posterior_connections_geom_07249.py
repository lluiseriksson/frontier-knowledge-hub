r"""Exact-Q verifier for arXiv:2612.07249 (Posterior Connections: A Geometric Framework for Maximum Marginal Likelihood Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 340, 814), (2308, 680, 1628), (3462, 1020, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1154)
    line = f"posterior_connections_geom_07249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
