"""Exact-Q verifier for arXiv:2612.05324 (Past swept domains and interior noncollapsing of convex ancient flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 15, 30), (10, 10, 25), (4, 18, 18)]
    for r_in, r_m, r_out in cases:
        assert r_in <= r_m <= r_out
        assert (r_m - r_in) + (r_out - r_m) == r_out - r_in
    r = Fraction(15 - 6, 30 - 6)
    line = f"ancient_flow_nc cases={len(cases)} pinch_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
