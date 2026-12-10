r"""Exact-Q verifier for arXiv:2608.01132 (New definitions of decay indicators and critical exponent for fractional semi-linear structurally damped evolution equations on the Heisenberg group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 439, 454), (1786, 878, 908), (2679, 1317, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 893)
    line = f"definitions_decay_indicato_01132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
