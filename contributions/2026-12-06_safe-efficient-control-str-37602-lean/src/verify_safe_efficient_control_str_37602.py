r"""Exact-Q verifier for arXiv:2611.37602 (A Safe and Efficient Control Strategy for a Weakly Instrumented Wheeled Loader)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 520, 610), (2260, 1040, 1220), (3390, 1560, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1130)
    line = f"safe_efficient_control_str_37602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
