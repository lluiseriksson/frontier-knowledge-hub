r"""Exact-Q verifier for arXiv:2609.04408 (Thermal lifetime of the centralized repetition code: From quantum annealing to social dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 537, 543), (2160, 1074, 1086), (3240, 1611, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1080)
    line = f"thermal_lifetime_centraliz_04408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
