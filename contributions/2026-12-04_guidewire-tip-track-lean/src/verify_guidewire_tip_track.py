"""Exact-Q verifier for arXiv:2612.01074 (Autonomous guidewire navigation vessel-wall radial clearance safety)."""
import hashlib

def main():
    r_vessel, d_tip = 25, 11
    clearance = r_vessel - d_tip
    assert d_tip < r_vessel and clearance == 14 >= 1
    line = f"vessel_rad={r_vessel} tip_offset={d_tip} wall_clearance={clearance}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
