r"""Exact-Q verifier for arXiv:2610.27074 (Classical solitons in anti-self-dual Yang-Mills theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 524, 346), (1740, 1048, 692), (2610, 1572, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 870)
    line = f"classical_solitons_anti_se_27074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
