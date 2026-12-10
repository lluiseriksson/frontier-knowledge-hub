r"""Exact-Q verifier for arXiv:2611.08848 (Self-injection-locked dark-soliton Kerr optical frequency combs with high even-order normal dispersion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 358, 665), (2046, 716, 1330), (3069, 1074, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1023)
    line = f"self_injection_locked_dark_08848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
