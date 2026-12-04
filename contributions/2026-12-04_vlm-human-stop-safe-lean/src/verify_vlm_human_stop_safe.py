"""Exact-Q verifier for arXiv:2612.00917 (VLM human-safety stopping distance vs clearance margin)."""
import hashlib

def main():
    d_react, d_brake, d_human = 12, 18, 40
    d_stop = d_react + d_brake
    assert d_stop == 30 < d_human and d_human - d_stop == 10
    line = f"stop_dist={d_stop} human_dist={d_human} safety_buffer={d_human - d_stop}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
