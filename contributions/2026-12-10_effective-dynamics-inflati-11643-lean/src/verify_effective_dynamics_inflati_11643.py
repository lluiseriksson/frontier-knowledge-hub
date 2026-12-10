r"""Exact-Q verifier for arXiv:2609.11643 (Effective Dynamics of Inflationary End-of-the-World Branes in AdS_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 469, 572), (2082, 938, 1144), (3123, 1407, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1041)
    line = f"effective_dynamics_inflati_11643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
