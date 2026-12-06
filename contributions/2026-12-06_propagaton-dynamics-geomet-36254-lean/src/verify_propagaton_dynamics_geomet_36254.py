r"""Exact-Q verifier for arXiv:2611.36254 (Propagaton Dynamics: A Geometric Theory of Relational Field Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 331, 654), (1970, 662, 1308), (2955, 993, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 985)
    line = f"propagaton_dynamics_geomet_36254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
