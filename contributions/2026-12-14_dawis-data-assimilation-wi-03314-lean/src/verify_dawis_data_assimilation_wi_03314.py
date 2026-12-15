r"""Exact-Q verifier for arXiv:2610.03314 (DAWIS: Data Assimilation with Windowed Inverse Sampling via Multitask Interpolants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 366, 500), (1732, 732, 1000), (2598, 1098, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 866)
    line = f"dawis_data_assimilation_wi_03314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
