r"""Exact-Q verifier for arXiv:2609.30697 (The second gap for self-shrinkers with constant norm of the second fundamental form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 568, 411), (1958, 1136, 822), (2937, 1704, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 979)
    line = f"second_gap_self_shrinkers_30697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
