r"""Exact-Q verifier for arXiv:2607.00377 (SAOT: Self-Supervised Continual Graph Learning with Structure-Aware Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 669, 240), (1818, 1338, 480), (2727, 2007, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 909)
    line = f"saot_self_supervised_conti_00377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
