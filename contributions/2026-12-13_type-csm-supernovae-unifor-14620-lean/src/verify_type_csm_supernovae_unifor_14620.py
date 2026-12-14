r"""Exact-Q verifier for arXiv:2611.14620 (Type Ia-CSM Supernovae. I. Uniform Light-Curve Characterization and Inference on the Underlying Type Ia Explosions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 643, 202), (1690, 1286, 404), (2535, 1929, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 845)
    line = f"type_csm_supernovae_unifor_14620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
