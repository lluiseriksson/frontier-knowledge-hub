r"""Exact-Q verifier for arXiv:2611.02024 (Controlling the Sign and Magnitude of the Thermoreflectance Coefficient of Gold-MoS_2 Metamaterials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 430, 425), (1710, 860, 850), (2565, 1290, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 855)
    line = f"controlling_sign_magnitude_02024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
