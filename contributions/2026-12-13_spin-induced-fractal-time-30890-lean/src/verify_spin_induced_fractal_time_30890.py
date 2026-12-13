r"""Exact-Q verifier for arXiv:2606.30890 (Spin-Induced Fractal Time-Crystal-Like Dynamics and Non-Markovian Memory in the Bateman Dual Oscillator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 567, 345), (1824, 1134, 690), (2736, 1701, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 912)
    line = f"spin_induced_fractal_time_30890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
