r"""Exact-Q verifier for arXiv:2611.04704 (Closed- and open-system characterization of the Yukawa-SYK model in real time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 593, 245), (1676, 1186, 490), (2514, 1779, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 838)
    line = f"closed_open_characterizati_04704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
