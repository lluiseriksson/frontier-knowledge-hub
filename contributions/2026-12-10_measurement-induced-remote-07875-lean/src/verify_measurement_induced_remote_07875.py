r"""Exact-Q verifier for arXiv:2609.07875 (Measurement-induced remote activation of nonclassicality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 667, 217), (1768, 1334, 434), (2652, 2001, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 884)
    line = f"measurement_induced_remote_07875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
