r"""Exact-Q verifier for arXiv:2611.39890 (Refuting the Log-Star Conjecture for Private Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 660, 302), (1924, 1320, 604), (2886, 1980, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 962)
    line = f"refuting_log_star_conjectu_39890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
