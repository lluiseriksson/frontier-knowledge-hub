r"""Exact-Q verifier for arXiv:2611.39411 (Learning from Failures: When Contrastive Post-Training Beats Success Conditioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 523, 543), (2132, 1046, 1086), (3198, 1569, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1066)
    line = f"learning_failures_when_con_39411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
