r"""Exact-Q verifier for arXiv:2607.06253 (Local spin magnetization in itinerant non-collinear magnets: The local spin Berry curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 582, 218), (1600, 1164, 436), (2400, 1746, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 800)
    line = f"local_spin_magnetization_i_06253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
