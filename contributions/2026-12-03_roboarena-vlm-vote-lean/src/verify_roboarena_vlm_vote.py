"""Exact-Q verifier for arXiv:2612.02846 (RoboArena 3,879-session VLM vs human A/B vote cost savings)."""
import hashlib

def main():
    sessions, c_human, c_vlm = 3879, 250, 5
    saved = sessions * (c_human - c_vlm)
    assert sessions * c_human - sessions * c_vlm == saved == 950355
    line = f"sessions={sessions} saved_cost={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
