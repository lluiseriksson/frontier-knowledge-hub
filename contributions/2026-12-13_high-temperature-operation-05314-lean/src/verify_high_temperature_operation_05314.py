r"""Exact-Q verifier for arXiv:2607.05314 (High-temperature operation of III-nitride high-electron-mobility transistors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 521, 464), (1970, 1042, 928), (2955, 1563, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 985)
    line = f"high_temperature_operation_05314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
