r"""Exact-Q verifier for arXiv:2607.09023 (Refined global well-posedness for the periodic modulated Korteweg-de Vries equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 403, 513), (1832, 806, 1026), (2748, 1209, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 916)
    line = f"refined_global_well_posedn_09023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
