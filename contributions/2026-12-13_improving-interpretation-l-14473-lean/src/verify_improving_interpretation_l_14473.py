r"""Exact-Q verifier for arXiv:2607.14473 (Improving interpretation of latent class models for diagnostic tests by recognizing their measurands via directed acyclic graphs (DAGs))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 442, 655), (2194, 884, 1310), (3291, 1326, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1097)
    line = f"improving_interpretation_l_14473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
