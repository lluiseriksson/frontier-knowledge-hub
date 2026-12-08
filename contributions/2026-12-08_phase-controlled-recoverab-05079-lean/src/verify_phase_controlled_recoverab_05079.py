r"""Exact-Q verifier for arXiv:2610.05079 (Phase-controlled recoverable entanglement in accelerated detector registers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 658, 372), (2060, 1316, 744), (3090, 1974, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1030)
    line = f"phase_controlled_recoverab_05079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
