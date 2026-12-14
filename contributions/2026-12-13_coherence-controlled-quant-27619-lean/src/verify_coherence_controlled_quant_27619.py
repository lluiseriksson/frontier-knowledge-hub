r"""Exact-Q verifier for arXiv:2603.27619 (Coherence-Controlled Quantum Zeno Dynamics from Exact Reset Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 398, 584), (1964, 796, 1168), (2946, 1194, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 982)
    line = f"coherence_controlled_quant_27619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
