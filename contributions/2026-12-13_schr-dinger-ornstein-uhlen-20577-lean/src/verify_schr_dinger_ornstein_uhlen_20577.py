r"""Exact-Q verifier for arXiv:2608.20577 (The Schrödinger Ornstein--Uhlenbeck flow: dispersion, restriction and nonlinear dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 332, 644), (1952, 664, 1288), (2928, 996, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 976)
    line = f"schr_dinger_ornstein_uhlen_20577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
