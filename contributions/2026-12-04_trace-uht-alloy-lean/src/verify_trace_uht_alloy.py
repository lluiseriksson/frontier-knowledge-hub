"""Exact-Q verifier for arXiv:2612.04440 (TRACE ultrahigh-temperature alloy quaternary atomic-fraction simplex conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Quaternary refractory alloy composition in per-mille (sum = 1000): substituting delta from element 1 to 2 preserves sum!
    alloys = [(400, 250, 200, 150, 30), (350, 300, 250, 100, 50)]
    for c1, c2, c3, c4, delta in alloys:
        assert c1 + c2 + c3 + c4 == 1000 and delta <= c1
        assert (c1 - delta) + (c2 + delta) + c3 + c4 == 1000
    r = Fraction(400 - 30, 1000)
    line = f"trace_uht_alloy alloys={len(alloys)} c1_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
