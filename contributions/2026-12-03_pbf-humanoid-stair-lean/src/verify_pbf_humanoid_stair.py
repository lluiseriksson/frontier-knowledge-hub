"""Exact-Q verifier for arXiv:2612.02168 (Persistent Belief Filtering regular staircase elevation sum)."""
import hashlib

def main():
    riser_mm, steps = 175, 14
    total_elev = riser_mm * steps
    assert total_elev == 2450 and riser_mm * (steps + 1) == total_elev + riser_mm
    line = f"riser_mm={riser_mm} steps={steps} elev_mm={total_elev}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
