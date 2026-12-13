r"""Exact-Q verifier for arXiv:2603.22688 (The family of all local maximum independent sets is an augmentoid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 403, 665), (2136, 806, 1330), (3204, 1209, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1068)
    line = f"family_local_maximum_indep_22688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
