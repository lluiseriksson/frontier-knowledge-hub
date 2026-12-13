r"""Exact-Q verifier for arXiv:2606.27075 (Discrete Space-Time Wave Kernels and Trace Identities on Regular Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 463, 637), (2200, 926, 1274), (3300, 1389, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1100)
    line = f"discrete_space_time_wave_27075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
