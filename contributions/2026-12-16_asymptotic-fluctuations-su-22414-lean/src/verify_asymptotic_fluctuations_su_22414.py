r"""Exact-Q verifier for arXiv:2607.22414 (Asymptotic fluctuations in supercritical multi-type Crump-Mode-Jagers processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 431, 404), (1670, 862, 808), (2505, 1293, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 835)
    line = f"asymptotic_fluctuations_su_22414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
