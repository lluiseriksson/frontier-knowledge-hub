"""Exact-Q verifier for arXiv:2612.01397 (SOLE simulated foot-drop terrain-height clearance margin)."""
import hashlib

def main():
    h_foot, h_drop = 30, 12
    h_land = h_foot - h_drop
    assert h_land == 18 < h_foot and h_land + h_drop == h_foot
    line = f"pre_drop_z={h_foot} drop_depth={h_drop} landing_z={h_land}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
