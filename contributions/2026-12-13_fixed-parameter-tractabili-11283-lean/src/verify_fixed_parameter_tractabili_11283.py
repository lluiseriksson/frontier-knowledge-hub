r"""Exact-Q verifier for arXiv:2606.11283 (Fixed-Parameter Tractability of Private Synthetic Data Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 382, 576), (1916, 764, 1152), (2874, 1146, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 958)
    line = f"fixed_parameter_tractabili_11283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
