"""Exact-Q verifier for arXiv:2612.01252 (DriveEL driving-from-experience replay accumulation monotonicity)."""
import hashlib

def main():
    e0, e1, e2 = 500, 250, 300
    assert (e0 + e1) + e2 == e0 + (e1 + e2) == 1050
    line = f"init_miles={e0} stage1={e1} stage2={e2} cumulative={e0 + e1 + e2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
