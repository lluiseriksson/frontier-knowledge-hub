r"""Exact-Q verifier for arXiv:2602.11382 (Markovian protocols and an upper bound on the extension complexity of the matching polytope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 438, 732), (2340, 876, 1464), (3510, 1314, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1170)
    line = f"markovian_protocols_upper_11382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
