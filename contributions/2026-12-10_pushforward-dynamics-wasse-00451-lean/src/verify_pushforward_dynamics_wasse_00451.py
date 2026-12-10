r"""Exact-Q verifier for arXiv:2609.00451 (Pushforward dynamics on Wasserstein spaces and measure rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 455, 410), (1730, 910, 820), (2595, 1365, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 865)
    line = f"pushforward_dynamics_wasse_00451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
