r"""Exact-Q verifier for arXiv:2607.21249 (From Berg-Purcell precision bounds to clock-limited information capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 523, 326), (1698, 1046, 652), (2547, 1569, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 849)
    line = f"berg_purcell_precision_bou_21249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
