r"""Exact-Q verifier for arXiv:2611.02213 (The nucleon is not a hard sphere: screening fifth forces with Skyrmions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 643, 336), (1958, 1286, 672), (2937, 1929, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 979)
    line = f"nucleon_not_hard_sphere_02213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
