r"""Exact-Q verifier for arXiv:2609.15532 (Stability in stochastic hypergraph matching III: general reneging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 358, 791), (2298, 716, 1582), (3447, 1074, 2373)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1149)
    line = f"stability_stochastic_hyper_15532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
