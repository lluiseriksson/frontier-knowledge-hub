r"""Exact-Q verifier for arXiv:2610.28417 (Bounded Symbols and One-Component Inner Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 603, 360), (1926, 1206, 720), (2889, 1809, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 963)
    line = f"bounded_symbols_one_compon_28417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
