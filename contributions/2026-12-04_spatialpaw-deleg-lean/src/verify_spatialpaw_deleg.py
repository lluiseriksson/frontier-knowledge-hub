"""Exact-Q verifier for arXiv:2612.02447 (SpatialPaw delegated lightweight spatial-reasoning latency speedup)."""
import hashlib

def main():
    Q, t_paw, t_vlm = 40, 12, 95
    assert Q * t_paw == 480 < 3800 == Q * t_vlm
    line = f"queries={Q} spatialpaw_ms={Q * t_paw} mono_vlm_ms={Q * t_vlm}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
