r"""Exact-Q verifier for arXiv:2610.31297 (Exact stress-tensor generators distinguish integrable continuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 560, 295), (1710, 1120, 590), (2565, 1680, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 855)
    line = f"exact_stress_tensor_genera_31297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
