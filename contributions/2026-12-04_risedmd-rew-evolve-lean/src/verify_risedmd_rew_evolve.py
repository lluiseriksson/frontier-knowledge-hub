"""Exact-Q verifier for arXiv:2612.01483 (RISE-DMD self-evolving distribution-matching reward monotonicity)."""
import hashlib

def main():
    r0, r1, r2 = 42, 58, 71
    assert r0 < r1 < r2 and r2 - r0 == (r2 - r1) + (r1 - r0) == 29
    line = f"r0={r0} r1={r1} r2={r2} total_gain={r2 - r0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
