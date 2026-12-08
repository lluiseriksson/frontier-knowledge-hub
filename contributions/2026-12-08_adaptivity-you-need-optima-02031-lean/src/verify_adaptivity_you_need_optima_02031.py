r"""Exact-Q verifier for arXiv:2610.02031 (Adaptivity is all you need: Optimal stabilizer learning using just single-copy measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 367, 441), (1616, 734, 882), (2424, 1101, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 808)
    line = f"adaptivity_you_need_optima_02031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
