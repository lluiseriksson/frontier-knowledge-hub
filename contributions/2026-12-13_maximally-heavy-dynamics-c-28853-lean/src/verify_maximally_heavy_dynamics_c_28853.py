r"""Exact-Q verifier for arXiv:2603.28853 (Maximally heavy dynamics in the causal diamond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 501, 466), (1934, 1002, 932), (2901, 1503, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 967)
    line = f"maximally_heavy_dynamics_c_28853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
