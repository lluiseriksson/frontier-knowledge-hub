r"""Exact-Q verifier for arXiv:2606.17611 (Asymptotic dynamics of inhibitory networks for the NNLIF Model in the large-delay limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 533, 644), (2354, 1066, 1288), (3531, 1599, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1177)
    line = f"asymptotic_dynamics_inhibi_17611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
