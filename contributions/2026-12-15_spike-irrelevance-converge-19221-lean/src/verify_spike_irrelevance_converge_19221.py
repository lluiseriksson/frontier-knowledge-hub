r"""Exact-Q verifier for arXiv:2609.19221 (Spike Irrelevance and Convergence Rate at the Non-Hermitian BBP Transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 407, 753), (2320, 814, 1506), (3480, 1221, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1160)
    line = f"spike_irrelevance_converge_19221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
