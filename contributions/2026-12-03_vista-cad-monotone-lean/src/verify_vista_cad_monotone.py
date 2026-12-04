"""Exact-Q verifier for arXiv:2612.02631 (VISTA-CAD deterministic verification gating)."""
import hashlib
from fractions import Fraction

def main():
    # Candidate revision sequence with error scores (lower is better)
    proposed = [10, 6, 14, 4, 9, 2]
    accepted = [proposed[0]]
    for e in proposed[1:]:
        accepted.append(e if e <= accepted[-1] else accepted[-1])
    assert accepted == [10, 6, 6, 4, 4, 2]
    for a, b in zip(accepted, accepted[1:]):
        assert b <= a
    assert accepted[-1] <= accepted[0]
    line = f"proposed={proposed} gated={accepted}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
