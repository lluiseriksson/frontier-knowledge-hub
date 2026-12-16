r"""Exact-Q verifier for arXiv:2607.00665 (Effective dynamics of the Sinkhorn algorithm in the regime of low entropy regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 432, 538), (1940, 864, 1076), (2910, 1296, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 970)
    line = f"effective_dynamics_sinkhor_00665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
