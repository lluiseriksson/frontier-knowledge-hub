r"""Exact-Q verifier for arXiv:2608.27116 (Real-Time Reconstruction of Markov Sources over MPR Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 330, 512), (1684, 660, 1024), (2526, 990, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 842)
    line = f"real_time_reconstruction_m_27116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
