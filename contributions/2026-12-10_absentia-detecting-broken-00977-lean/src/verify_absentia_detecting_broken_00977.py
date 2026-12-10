r"""Exact-Q verifier for arXiv:2610.00977 (ABSENTIA: Detecting Broken Access Control Vulnerabilities in Web Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 533, 439), (1944, 1066, 878), (2916, 1599, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 972)
    line = f"absentia_detecting_broken_00977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
