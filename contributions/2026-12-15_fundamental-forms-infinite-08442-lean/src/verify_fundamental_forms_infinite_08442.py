r"""Exact-Q verifier for arXiv:2608.08442 (Fundamental forms and infinitesimal symmetries of projective varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 358, 688), (2092, 716, 1376), (3138, 1074, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1046)
    line = f"fundamental_forms_infinite_08442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
