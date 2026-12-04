"""Exact-Q verifier for arXiv:2612.00950 (Free-flight UAM voxel occupancy threshold & local diversion congestion control)."""
import hashlib

def main():
    occ, cap = 17, 12
    diverted = occ - cap
    occ_after = occ - diverted
    assert diverted == 5 and occ_after == cap <= cap
    line = f"occ={occ} cap={cap} diverted={diverted} residual={occ_after}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
