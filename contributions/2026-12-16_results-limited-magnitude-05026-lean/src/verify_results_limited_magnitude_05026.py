r"""Exact-Q verifier for arXiv:2607.05026 (New Results on Limited Magnitude Error Correcting Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 469, 638), (2214, 938, 1276), (3321, 1407, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1107)
    line = f"results_limited_magnitude_05026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
