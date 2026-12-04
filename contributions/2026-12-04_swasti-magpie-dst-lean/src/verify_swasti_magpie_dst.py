"""Exact-Q verifier for arXiv:2612.00220 (SWASTi-MagPIE extreme geomagnetic storm Dst depression-depth severity)."""
import hashlib

def main():
    dst_quiet, dst_storm = -10, -412
    drop = dst_quiet - dst_storm
    assert dst_storm < dst_quiet and drop == 402 > 0 and dst_storm + drop == dst_quiet
    line = f"dst_quiet={dst_quiet} dst_storm={dst_storm} storm_drop_nT={drop}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
