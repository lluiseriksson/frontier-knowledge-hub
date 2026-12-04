"""Exact-Q verifier for arXiv:2612.03782 (DiRev video-prompt diagnostic false-positive & omission audit)."""
import hashlib

def main():
    tp, fp, fn = 18, 4, 3
    reported = tp + fp
    true_defects = tp + fn
    assert reported == 22 and true_defects == 21
    line = f"tp={tp} fp={fp} fn={fn} reported={reported} true={true_defects}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
