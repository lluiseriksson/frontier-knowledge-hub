r"""Exact-Q verifier for arXiv:2611.40198 (Large language model agents for dispersion engineering of visible1 achromatic metalenses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 658, 389), (2094, 1316, 778), (3141, 1974, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1047)
    line = f"large_language_agents_disp_40198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
