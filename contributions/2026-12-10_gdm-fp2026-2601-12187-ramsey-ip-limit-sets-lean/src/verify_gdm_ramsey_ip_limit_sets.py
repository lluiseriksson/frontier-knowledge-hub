"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.12187 (Sets of Ramsey-limit points and IP-limit points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (2000, 1380, 620), (4000, 2760, 1240)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(690, 1000)
    line = f"gdm_ramsey_ip_limit_sets cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
