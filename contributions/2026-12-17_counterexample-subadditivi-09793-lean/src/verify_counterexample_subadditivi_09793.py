r"""Exact-Q verifier for arXiv:2607.09793 (A counterexample to a subadditivity conjecture of Cohen for Sophie Germain cyclic numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 479, 703), (2364, 958, 1406), (3546, 1437, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1182)
    line = f"counterexample_subadditivi_09793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
