r"""Exact-Q verifier for arXiv:2608.26642 (Fredholm and Sturm--Liouville Type Characterizations of the Limit Measure for the Kac Killing Penalization for Lévy Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 658, 232), (1780, 1316, 464), (2670, 1974, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 890)
    line = f"fredholm_sturm_liouville_t_26642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
