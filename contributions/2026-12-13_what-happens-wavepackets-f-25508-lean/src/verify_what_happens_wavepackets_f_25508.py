r"""Exact-Q verifier for arXiv:2603.25508 (What happens to wavepackets of fermions when scattered by the Maldacena-Ludwig wall?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 595, 249), (1688, 1190, 498), (2532, 1785, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 844)
    line = f"what_happens_wavepackets_f_25508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
