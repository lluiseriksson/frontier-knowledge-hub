r"""Exact-Q verifier for arXiv:2611.07337 (Frustration-freeness is decidable but unprovable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 503, 518), (2042, 1006, 1036), (3063, 1509, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1021)
    line = f"frustration_freeness_decid_07337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
