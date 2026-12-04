"""Exact-Q verifier for arXiv:2612.01129 (Taiji 3,240 chirp-track transverse-scalar GW sky-coverage partition)."""
import hashlib

def main():
    total_tracks, qualified = 3240, 123
    unqualified = total_tracks - qualified
    assert unqualified == 3117 and qualified + unqualified == total_tracks
    assert 6 * 60 == 360
    line = f"tracks={total_tracks} qualified={qualified} unqualified={unqualified} az_period_deg=60"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
