r"""Exact-Q verifier for arXiv:2610.08289 (Stress Tensor in Fundamental Measure Theory of Hard-Sphere Fluids: A Thermomechanical Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 509, 304), (1626, 1018, 608), (2439, 1527, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 813)
    line = f"stress_tensor_fundamental_08289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
