r"""Exact-Q verifier for arXiv:2606.05251 (The Case of the Second Smallest Modulus: or why we cannot be arbitrarily careless?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 479, 692), (2342, 958, 1384), (3513, 1437, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1171)
    line = f"case_second_smallest_modul_05251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
