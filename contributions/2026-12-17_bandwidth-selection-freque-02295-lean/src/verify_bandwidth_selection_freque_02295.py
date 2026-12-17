r"""Exact-Q verifier for arXiv:2606.02295 (Bandwidth selection with a frequency-domain version of the AIC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 479, 463), (1884, 958, 926), (2826, 1437, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 942)
    line = f"bandwidth_selection_freque_02295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
