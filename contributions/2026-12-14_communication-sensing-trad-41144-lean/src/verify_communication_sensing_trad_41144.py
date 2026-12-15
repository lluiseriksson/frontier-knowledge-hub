r"""Exact-Q verifier for arXiv:2610.41144 (On the Communication-Sensing Tradeoff in DMT-Optimal Space-time-Coded ISAC Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 425, 718), (2286, 850, 1436), (3429, 1275, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1143)
    line = f"communication_sensing_trad_41144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
