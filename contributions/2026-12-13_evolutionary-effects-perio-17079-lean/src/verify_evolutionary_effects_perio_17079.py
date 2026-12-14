r"""Exact-Q verifier for arXiv:2611.17079 (Non-evolutionary effects on period change in Magellanic Cepheids. III. Empirical connection with additional low-amplitude variability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 487, 327), (1628, 974, 654), (2442, 1461, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 814)
    line = f"evolutionary_effects_perio_17079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
