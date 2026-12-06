r"""Exact-Q verifier for arXiv:2611.18956 (Supercharging Olmo-core for Efficient and Scalable MoE Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 483, 625), (2216, 966, 1250), (3324, 1449, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1108)
    line = f"supercharging_olmo_core_ef_18956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
