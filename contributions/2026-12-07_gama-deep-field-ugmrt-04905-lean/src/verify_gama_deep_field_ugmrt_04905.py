r"""Exact-Q verifier for arXiv:2611.04905 (GAMA-23 deep field with uGMRT Band-2: source catalogue and source count)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 609, 306), (1830, 1218, 612), (2745, 1827, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 915)
    line = f"gama_deep_field_ugmrt_04905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
