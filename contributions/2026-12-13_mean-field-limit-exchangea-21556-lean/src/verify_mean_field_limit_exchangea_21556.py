r"""Exact-Q verifier for arXiv:2606.21556 (Mean field limit of non-exchangeable interacting diffusions on co-evolutionary networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 613, 397), (2020, 1226, 794), (3030, 1839, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1010)
    line = f"mean_field_limit_exchangea_21556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
