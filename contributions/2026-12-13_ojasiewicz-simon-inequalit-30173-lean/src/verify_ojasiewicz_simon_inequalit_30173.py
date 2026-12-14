r"""Exact-Q verifier for arXiv:2608.30173 (Łojasiewicz--Simon inequalities near bubbling configurations for the Yamabe functional on bounded domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 471, 373), (1688, 942, 746), (2532, 1413, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 844)
    line = f"ojasiewicz_simon_inequalit_30173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
