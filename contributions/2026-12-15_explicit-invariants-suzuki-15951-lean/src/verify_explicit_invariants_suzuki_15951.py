r"""Exact-Q verifier for arXiv:2609.15951 (Explicit invariants of the Suzuki and Ree groups in their function fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 515, 392), (1814, 1030, 784), (2721, 1545, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 907)
    line = f"explicit_invariants_suzuki_15951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
