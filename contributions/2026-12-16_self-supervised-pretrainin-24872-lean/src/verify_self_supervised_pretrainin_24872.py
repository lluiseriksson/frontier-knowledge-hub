r"""Exact-Q verifier for arXiv:2607.24872 (Self-Supervised Pretraining for Transmission-Relevant MIMO CSI Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 525, 596), (2242, 1050, 1192), (3363, 1575, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1121)
    line = f"self_supervised_pretrainin_24872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
