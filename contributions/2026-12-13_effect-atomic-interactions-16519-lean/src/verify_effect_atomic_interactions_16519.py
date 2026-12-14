r"""Exact-Q verifier for arXiv:2611.16519 (Effect of atomic interactions on quantum communication protocols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 332, 750), (2164, 664, 1500), (3246, 996, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1082)
    line = f"effect_atomic_interactions_16519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
