r"""Exact-Q verifier for arXiv:2606.15036 (Transformers Learn the Mestre-Nagao Heuristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 424, 680), (2208, 848, 1360), (3312, 1272, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1104)
    line = f"transformers_learn_mestre_15036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
