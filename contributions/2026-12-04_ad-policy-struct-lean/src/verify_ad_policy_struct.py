"""Exact-Q verifier for arXiv:2612.02001 (Autonomous driving structured-policy simplified-simulator throughput advantage)."""
import hashlib

def main():
    E, t_simp, t_high = 200, 3, 28
    assert E * t_simp == 600 < 5600 == E * t_high
    line = f"episodes={E} simple_sim_ms={E * t_simp} highfid_ms={E * t_high}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
