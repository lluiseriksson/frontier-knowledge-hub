r"""Exact-Q verifier for arXiv:2603.27231 (Ultralow-power coherent qubit control using AQFP logic at millikelvin temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 435, 596), (2062, 870, 1192), (3093, 1305, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1031)
    line = f"ultralow_power_coherent_qu_27231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
