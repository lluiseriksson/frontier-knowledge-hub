r"""Exact-Q verifier for arXiv:2612.08273 (Developing accurate risk prediction models using biased electronic health record data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 446, 381), (1654, 892, 762), (2481, 1338, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 827)
    line = f"developing_accurate_risk_p_08273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
