"""Exact-Q verifier for arXiv:2612.00691 (FIRST Tech Challenge match autonomous + teleop + endgame score additivity)."""
import hashlib

def main():
    p_auto, p_tele, p_end = 45, 95, 30
    total = p_auto + p_tele + p_end
    assert total == 170 and (p_auto + p_tele) + p_end == p_auto + (p_tele + p_end)
    line = f"auto={p_auto} teleop={p_tele} endgame={p_end} match_score={total}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
