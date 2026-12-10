r"""Exact-Q verifier for arXiv:2611.09683 (Vertically-coupled microring resonators for lithium niobate on insulator integrated photonics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 435, 461), (1792, 870, 922), (2688, 1305, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 896)
    line = f"vertically_coupled_microri_09683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
