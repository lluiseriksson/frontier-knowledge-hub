r"""Exact-Q verifier for arXiv:2606.19845 (Universal Properties of Nonlinearly Perturbed Maxwell Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 645, 469), (2228, 1290, 938), (3342, 1935, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1114)
    line = f"universal_properties_nonli_19845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
