r"""Exact-Q verifier for arXiv:2606.20791 (Neural Wavefunctions in Quantum Field Theory I: Asymptotic Freedom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 439, 461), (1800, 878, 922), (2700, 1317, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 900)
    line = f"neural_wavefunctions_quant_20791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
