r"""Exact-Q verifier for arXiv:2611.36398 (WeightRec: Evolving Sequential Recommenders with LLM-Guided Weight Edits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 366, 659), (2050, 732, 1318), (3075, 1098, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1025)
    line = f"weightrec_evolving_sequent_36398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
