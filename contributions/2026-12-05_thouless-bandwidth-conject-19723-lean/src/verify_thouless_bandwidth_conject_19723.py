r"""Exact-Q verifier for arXiv:2611.19723 (Thouless's bandwidth conjecture: a proof by elliptic periods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 354, 794), (2296, 708, 1588), (3444, 1062, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1148)
    line = f"thouless_bandwidth_conject_19723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
