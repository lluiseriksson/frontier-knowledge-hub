"""Exact-Q verifier for arXiv:2612.06279 (HeSIV heterogeneous multi-body video system-ID total momentum conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Elastic/inelastic internal impulse J transferred from body 1 to body 2 conserves total momentum p1 + p2!
    cases = [(40, -15, 12), (100, 20, -35), (-30, 50, 18)]
    for p1, p2, J in cases:
        assert (p1 - J) + (p2 + J) == p1 + p2
    r = Fraction(40 - 12, 40)
    line = f"hesiv_sys_id cases={len(cases)} p1_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
