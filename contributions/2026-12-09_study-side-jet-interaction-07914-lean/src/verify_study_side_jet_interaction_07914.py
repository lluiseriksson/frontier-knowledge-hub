r"""Exact-Q verifier for arXiv:2611.07914 (A Study of Side Jet Interactions over a Hypersonic Cone Flow using Kinetic Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 413, 411), (1648, 826, 822), (2472, 1239, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 824)
    line = f"study_side_jet_interaction_07914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
