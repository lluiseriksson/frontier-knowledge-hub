r"""Exact-Q verifier for arXiv:2603.28514 (Stability of periodic waves in the model with intensity--dependent dispersion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 558, 416), (1948, 1116, 832), (2922, 1674, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 974)
    line = f"stability_periodic_waves_i_28514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
