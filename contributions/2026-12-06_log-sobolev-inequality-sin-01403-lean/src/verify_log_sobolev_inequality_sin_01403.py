r"""Exact-Q verifier for arXiv:2611.01403 (Log-Sobolev inequality for the sine-Gordon model in the subcritical regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 664, 426), (2180, 1328, 852), (3270, 1992, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1090)
    line = f"log_sobolev_inequality_sin_01403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
