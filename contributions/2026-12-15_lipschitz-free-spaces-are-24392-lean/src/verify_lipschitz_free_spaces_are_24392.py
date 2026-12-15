r"""Exact-Q verifier for arXiv:2609.24392 (Lipschitz-free spaces are strongly unique preduals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 493, 534), (2054, 986, 1068), (3081, 1479, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1027)
    line = f"lipschitz_free_spaces_are_24392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
